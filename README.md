# GTG — updated GitHub and Netlify package

This package contains the updated website supplied on 16 December 2026. It uses a repository-root homepage and keeps the current content, design, RFQ behavior and clean page routes.

```text
index.html                  Homepage
products/, solutions/, ...  Website pages; each contains index.html
assets/
  css/style.css             Styles
  js/app.js                 Browser interactions
  images/                   Logo and website photographs
  data/search-index.json    Search data
  documents/                Corporate profile PDF
src/                        Editable Python generator and content
  build.py
  content.py
  catalog_expansion.py
  brands.py
  check.py
docs/                       Original notes and validation
netlify.toml                Publish directory: .
404.html                    Missing-page fallback
DEPLOYMENT.md               Upload instructions
```

## Deploy

Upload the contents of this folder directly to the intended GitHub repository root. Do not put this whole folder inside another repository subfolder. Netlify: publish directory `.` (one dot), base directory empty, package directory empty, build command empty. No Python or npm command is required for deployment.

For an existing repository, back up the old checkout and replace its old website files with this package while preserving `.git` and unrelated project configuration. Copying over an older version without removing obsolete pages can leave the old pages available. See DEPLOYMENT.md.

## Edit and rebuild

Edit `src/content.py`, `src/catalog_expansion.py` and `src/brands.py` for content; `src/build.py` for templates. Run `python src/build.py` with Python 3 to regenerate root and nested HTML pages and `assets/data/search-index.json`. Run `python src/check.py` for link, heading, ID, navigation-control and search-index checks. Scripts now resolve the project root from their own location. The Python commands have not been executed in this environment because Python is unavailable.

Styles and browser behavior live in `assets/css/style.css` and `assets/js/app.js`. Existing images and PDF are bundled; they do not need regeneration. Preview over HTTP rather than double-clicking the HTML files, because asset and navigation URLs start from the site root.

## Current behavior

The RFQ form prepares a local draft; it does not send an enquiry or use a database, CRM or mail service. Search loads its bundled JSON file. The supplied noindex/nofollow metadata and private-preview wording are retained. A private gate from the previous hosting platform is not transferred to Netlify.

The original source folder was backed up before restructuring. No GitHub push or Netlify deployment was performed while preparing this package.
