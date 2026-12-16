# Validation — updated GTG structure

Checked on 16 December 2026.

- 81 supplied HTML pages retained; one missing-page fallback added.
- 82 HTML pages and 10,710 local page, asset, fragment and search-index references checked with no missing targets.
- Unique HTML IDs, one H1 per page and aria-controls targets checked.
- All 82 pages checked in Chromium at 1440 and 375 px: 164 page/viewport checks, with no detected horizontal overflow or broken images.
- Homepage screenshots visually inspected at desktop and phone sizes.
- Search loaded the relocated JSON index and returned seven results for “server”.
- RFQ form created its local draft with test inputs.
- Mobile menu opened and closed using Escape.
- JavaScript syntax validated with Node.

Python generator/check execution was unavailable locally because Python is not installed. Their paths were updated to the repository-root layout; deployment uses the included static files and needs no build command.

No GitHub push or Netlify deployment was performed. Confirm the production branch and published commit on Netlify after uploading.
