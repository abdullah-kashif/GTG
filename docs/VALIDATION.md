# Version 9 validation — 17 December 2026

- 120 HTML pages, 117 search entries and 17,067 local references checked: no missing page, asset, fragment or control targets.
- 120 pages checked in Chromium at 1440 and 375 px: 240 checks with no detected horizontal overflow or broken images.
- Search returned 16 results for server using its bundled JSON index.
- RFQ form, server-rules library and server configurator were present on Request a Quote.
- All 8 supplied server-rules tests passed.
- app.js, project-rfq.js and server-builder.js passed Node syntax checks.
- All prepared website files were hash-verified after copying into the Git checkout.

Python regeneration was not run because Python is unavailable. The bundled static website requires no Python build at deployment.
