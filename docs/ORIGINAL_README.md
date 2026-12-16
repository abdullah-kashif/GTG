# GTG website source and static deployment files

Snapshot of the private GTG sales-first test website, published revision 6 (15 December 2026).

## Contents
- `dist/`: ready-to-serve HTML pages, CSS, JavaScript, search data, images and the existing corporate profile PDF.
- `src/`: editable Python page generator, content and manufacturer catalogue, plus link checks.

## Preview on Windows
Open a terminal in this folder and run `py -m http.server 8000 --directory dist`.
On macOS or Linux, use `python3 -m http.server 8000 --directory dist`.
Open http://localhost:8000. Serve the directory rather than double-clicking `index.html`; links and assets use site-root paths.

## Edit, build and check
Edit `src/content.py`, `src/catalog_expansion.py` and `src/brands.py` for content and catalogue changes, and `src/build.py` for templates. The site CSS and JavaScript are in `dist/style.css` and `dist/app.js`. From this folder, run `python src/build.py` (or `py src/build.py` on Windows) to regenerate HTML and search data, then run `python src/check.py` (or `py src/check.py`). No package installation is required.

## Hosting and RFQ behavior
Use `dist/` as the document root of a static host that serves directory indexes. The ZIP omits the ChatGPT Site hosting manifest, repository metadata and credentials. The ChatGPT owner's sign-in gate is not included; configure access control on any separate demonstration host before sharing it.

The RFQ form generates a local browser-only draft. It does not send enquiries or use a database, CRM connection, or mail service.
