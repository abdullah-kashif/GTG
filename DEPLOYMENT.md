# GitHub and Netlify — one-time setup

1. Extract this ZIP to a new local folder. You should immediately see index.html, assets, source, docs and netlify.toml.
2. Open the intended GTG GitHub repository. Upload the extracted files and folders directly at the repository root; commit the changes. For an existing site, replace its previous website files rather than nesting the new package inside the old structure. Keep existing Git history and unrelated project settings.
3. In Netlify, import that repository or open the project already connected to it.
4. Open Project configuration > Developer settings > Continuous deployment > Build settings. Use:

| Setting | Value |
|---|---|
| Base directory | Empty |
| Package directory | Empty |
| Build command | Empty |
| Publish directory | . |

5. Save. The included netlify.toml also sets publish to one dot. Do not use the old dist value.
6. Verify the production branch contains your new files. Trigger a deployment, or allow the GitHub push to deploy automatically.
7. After Published, open the Netlify URL and hard refresh. Check Home, Products, /about/, /solution-planner/, contact, and the corporate profile download.

The ZIP contains no .git directory and no dependencies to install. Use an existing cloned repository for Git commands, or the GitHub upload page. Merely extracting the ZIP does not initialize Git.

## Preview

Serve this folder over HTTP; for example, with Python 3 installed:

```text
python -m http.server 8080
```

Open http://localhost:8080/. Clean URLs and root-relative assets require a web server; double-clicking the HTML files is not a reliable preview.

## Hosting behavior

Netlify publishes the repository root, applies _headers, and returns 404 for /source/* and /docs/* through netlify.toml. The .html pages and clean-route index copies are both included. There is no catch-all SPA redirect.

The bundled noindex/nofollow meta tags are retained. If search indexing is wanted, remove that tag from source/build.py and regenerate all pages before committing. Public access and search indexing are separate settings.

Contact and product forms prepare local files; they do not send requests to GTG. A backend integration would be separate work.

## Changes from the supplied ZIP

- Homepage and all published pages moved from dist to the repository root.
- Styles, scripts, images, fonts and PDFs separated into their respective assets subfolders.
- All HTML/CSS links and generator output paths updated to match.
- Python generators moved to source; original records and licenses moved to docs.
- Explicit UTF-8 HTML output and reuse of bundled fonts for optional artwork generation.
- Netlify root publication settings, a 404 page, deployment instructions and refreshed checksums added.

Original documents in docs are retained as historical records; their old dist paths are superseded by this document.
