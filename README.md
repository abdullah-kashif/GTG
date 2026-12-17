# GTG website — Version 9 update (17 December 2026)

Updated source supplied in GTG_Website_Source_V9 (1).zip, prepared for the existing GTG GitHub repository and Netlify root deployment.

- index.html and the page directories are at the repository root.
- assets/ contains the supplied images and other media.
- style.css, app.js, project-rfq.js, server-builder.js and server-rules.js remain together at the web root, matching the supplied release URLs.
- search-index.json, rfq-models.json and server-profiles.json are runtime data files; keep them at the root.
- src/ contains editable Python code and curated source data.
- tests/ contains the server-rules tests.
- docs/ contains the original release notes and validation results.

Netlify: publish directory `.`, base directory empty, package directory empty, build command empty. The included netlify.toml defines this. No Python or npm build is required to deploy the bundled static pages.

Optional edits: run `python src/build.py` with Python 3 to regenerate HTML and runtime data at the root, then `python src/check.py` and `node --test tests/server-rules.test.cjs`. The source and test paths have been adjusted from dist/ to the root. Python regeneration was not executed locally because Python is unavailable.

Preview over HTTP, for example `python -m http.server 8000`. Root-relative URLs need a web server. RFQ and BOM workflows prepare browser-local drafts; the supplied preview wording and robots settings are preserved.

Source cache files and the ChatGPT Sites manifest are excluded from this GitHub deployment. Original release notes are retained in docs/ORIGINAL_DEPLOYMENT.txt; their historical dist/ path is superseded by these instructions.
