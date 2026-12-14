# GTG V10 — GitHub-ready package

This is the supplied GTG Version 10 website reorganized for a repository-root deployment. Company content and existing features are preserved. No BMC website files are included.

## Folder structure

```text
index.html                    Homepage, at the top level
about.html, products.html...  Compatible .html page URLs
about/index.html, ...        Clean page routes, e.g. /about/
assets/
  css/styles.css             Shared stylesheet
  js/script.js               Shared interactions
  images/                    Logos, hero and illustrations
  fonts/                     Bundled font files
  documents/                 GTG corporate profile PDF
source/
  build.py                   Optional HTML generator
  build_assets.py            Optional artwork generator
docs/
  BRAND_GUIDELINES.md         Supplied branding documentation
  ORIGINAL_*.md / *.txt       Original package records; historical paths
  licenses/                  Font licenses
  VALIDATION.md              Verification results
_headers                     Static hosting security headers
netlify.toml                 Netlify publish directory: .
404.html                     Missing-page fallback
DEPLOYMENT.md                Upload instructions
SOURCE_MANIFEST_SHA256.txt   Checksums for this revised package
```

The page-named folders are intentional: each holds the index page for its clean URL. Keep them and the .html compatibility copies. The top-level index.html is the homepage.

## Deploy

Extract the ZIP and upload its CONTENTS directly to the intended GitHub repository root. Do not upload the ZIP itself or wrap the files inside another project folder. Connect that repository to Netlify. Leave base directory, package directory and build command empty; publish directory is one dot: `.`.

See DEPLOYMENT.md for steps. No dependencies, npm command or Python execution are needed for Netlify deployment.

## Editing and regeneration

Edit shared presentation in assets/css/styles.css and interactions in assets/js/script.js. Edit page content in source/build.py and run `python source/build.py` with Python 3 to regenerate the root .html pages and clean-route directories. Output uses UTF-8. Direct HTML edits must also be reflected in the generator before rebuilding.

Assets are already bundled. Optional `python source/build_assets.py` writes illustrations into assets/images and reuses bundled fonts in assets/fonts. It does not regenerate the supplied hero photograph or PDF. Missing fonts require a suitable source installation; do not run asset generation to deploy.

## Current behavior

Product requests and contact inquiries download local text briefs. The solution planner is a local rules-based workflow. There is no automatic submission, email delivery, CRM, database or live AI backend.

Pages retain the supplied noindex/nofollow setting. This blocks intended search indexing, not public access. Any private access gate from the previous hosting platform is not transferred to Netlify.
"# GTG" 
"# GTG" 
