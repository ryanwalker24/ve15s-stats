# Virginia Elite 15s stats

Team stats site, published with GitHub Pages at https://ryanwalker24.github.io/ve15s-stats/

`_build/` holds the tools that rebuild `index.html` after each tournament (not part of the website):
- `add_csv.py season.json export.csv "12.13 CHRVA"` adds a tournament from the "summary by player" CSV export
- `build_site.py season.json ../index.html --analytics vae15s` rebuilds the page from `template.html` (with the GoatCounter visitor counter; dashboard at https://vae15s.goatcounter.com)
- `add_result.py season.json result.json` adds or replaces a tournament result
