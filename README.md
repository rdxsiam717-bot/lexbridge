# Lexbridge

Column Monolith website. Black graphite with indigo plus gold in dark mode. Warm ivory with graphite plus indigo plus gold in light mode. Monumental serif typography with gold hairlines.

Live address after Pages deployment: https://hriduan-workspace.github.io/lexbridge/
Custom domain skipped for now by owner direction on 1 January 2027.
Custom domain switch later: change `baseUrl` in `site.config.json` at the repository root source config `~/workspace/lexbridge/site.config.json` to the new domain with no trailing slash. Rebuild with `python3 build_v2.py`. Redeploy. Canonical tags with Open Graph URLs plus sitemap plus robots plus structured data plus share links update from that one value. Internal links stay clean with relative paths.

Clean routes: `/` plus `/practice-areas/` plus `/about/` plus `/contact/`.
Qualified lawyer gate stands on every page. General information only. No advice claim. No outcome promise. Unknown fields read not stated.

Run locally: `python3 -m http.server 8000`
Test locally: `python3 tests/test_site.py`
