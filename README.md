# Virginia Elite 15s stats

Team stats site, published with GitHub Pages at https://ryanwalker24.github.io/ve15s-stats/

`_build/` holds the tools that rebuild `index.html` after each tournament (not part of the website):
- `add_csv.py season.json export.csv "12.13 CHRVA"` adds a tournament from the "summary by player" CSV export
- `build_site.py season.json ../index.html` rebuilds the page from `template.html`
