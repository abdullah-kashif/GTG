# GTG Website — Source Code and Server Deployment
Published version: **10**  
Website: https://gtg-global-technology.ejaz496464.chatgpt.site  
Source commit: `e269cd8eab1d07a885b7d2fc46766efc25b20d09`  
Date packaged: 14 December 2026  
Distinct pages: 29 (includes articles and contact; GTG also contains clean-route index copies).

## Files
- `dist/`: complete published static website, including all HTML, CSS, JavaScript, images and bundled assets. Deploy the contents of this directory.
- `build.py`: original editable Python page-generation source.
- `build_assets.py`: original illustration/asset generation script.
- `README.md`: original project documentation, including business and technical context.
- Other included root files are original brand/font documentation when present.
- `SOURCE_MANIFEST_SHA256.txt`: SHA-256 manifest of exact source snapshot files; excludes these two new packaging documents.

The website runs as static HTML/CSS/JavaScript. Python is not required on the hosting server, and no database/application server or package installation is required for the existing demo. The archive contains the exact committed public-facing code and assets for the published version, excluding ChatGPT-specific project identity/configuration and Git history.

## Quick preview
1. Extract the ZIP.
2. From the extracted folder, run `python -m http.server 8080 --directory dist` (on Windows use `py -m http.server 8080 --directory dist` if needed).
3. Open http://localhost:8080/ for local review. This is a development preview, not a production server.

## Deploy on your own server
1. Prepare a dedicated hostname/document root for this website.
2. Upload **the contents of dist/** as its document root, keeping folder names and assets intact. Set index.html as default.
3. Preserve existing .html links and support directory index routes. If you need clean links without .html, configure the web server to serve the corresponding .html file when a matching directory index does not exist (especially BMC).
4. Configure HTTPS, restricted staging access and host-specific response headers. `dist/_headers` is a reference for compatible static hosting and is not automatically honored by every server.
5. Verify homepage, direct page routes, images, responsive layouts and local interaction flows. Keep management review private; the ChatGPT owner-only authentication gate is platform-level and is NOT transferred by this ZIP.
6. Before a public launch, obtain management approval, verify all claims and business details, and configure/review any future inquiry integration.

## Editing
HTML pages, CSS and JavaScript may be edited directly under dist/. To regenerate HTML from source, run `python build.py` in the project folder. Preserve all bundled assets. The original generation script is included for reference; regenerating artwork is optional and may vary if environment-specific font paths are unavailable. Use the bundled assets for deployment without regeneration.

## Scope limitations
This is the current static demonstration, not a production backend or CRM integration. Do not treat local forms as automatically submitting customer data. No mailbox extracts, private business datasets, platform secrets or credentials have been included. Existing site privacy is not changed by generating this ZIP.

GTG's included PDF is the one actually deployed in Version 10 (16-page contact-corrected profile). The separate 21-page enterprise review profile is not silently substituted into this exact source snapshot.
