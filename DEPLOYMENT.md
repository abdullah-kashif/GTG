# Netlify deployment

Push this repository's update to its connected production branch. Netlify should deploy automatically.

Settings: base directory empty, package directory empty, build command empty, publish directory `.`.

After Published, check the homepage, product catalogue, Search, Request a Quote, server BOM configurator and PDF links. A Published status alone does not verify that every feature loads. Source and test directory URLs are blocked by netlify.toml. The missing-page fallback is 404.html.
