# GitHub and Netlify deployment

1. Extract the supplied ZIP. At its top level you must see index.html, assets, src, netlify.toml and the page folders.
2. Use the existing clone of the correct GTG GitHub repository. Back it up before replacing an older website.
3. Keep its `.git` directory. Replace the previous website's files and folders with the CONTENTS of this package, so index.html is beside .git. Do not copy another .git directory and do not nest the new package inside the old project.
4. In that repository's terminal, run these commands separately:

```text
git status
git add .
git commit -m "Update GTG website and deployment structure"
git push
```

5. Refresh GitHub and confirm index.html, assets and netlify.toml are visible at the repository root. A repository containing only README.md will produce a missing homepage.
6. In Netlify's build settings use:

| Setting | Value |
|---|---|
| Base directory | Empty |
| Package directory | Empty |
| Build command | Empty |
| Publish directory | . |

7. Save and deploy the new commit. After Published, hard-refresh the live website. Test Home, navigation, a product page, Search, Request a Quote, and the corporate profile PDF.

The included netlify.toml defines the same publish directory. Source and docs URLs return 404. There is no SPA fallback; the supplied directory index pages are retained.

## Local preview

With Python 3 installed, run this in the project root:

```text
python -m http.server 8000
```

Open http://localhost:8000/. Do not use `--directory dist`: that directory is no longer used.

## Structure changes

- dist/index.html and page folders moved to the root.
- Styles moved to assets/css; JavaScript to assets/js; photographs and logo to assets/images.
- Search JSON moved to assets/data; PDF moved to assets/documents.
- HTML, JavaScript and Python generator paths updated consistently.
- src/check.py updated to validate the root structure and read UTF-8 explicitly.
- Original notes retained in docs/ORIGINAL_README.md as a historical record.

RFQ remains a local draft. Search indexing remains disabled by the supplied robots meta tag. Netlify access control, if needed, is configured separately from search indexing.
