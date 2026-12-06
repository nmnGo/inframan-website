# Inframan public website

[www.getinframan.online](https://www.getinframan.online/) redirects to [getinframan.online](https://getinframan.online/). The public marketing site, blog and documentation are static files. The verified December 7, 2026 snapshot is tagged `www-2026-12-07` and corresponds to production version 59.

## Restore the published website

Use a new directory to leave any work in progress untouched.

```sh
git clone --branch www-2026-12-07 --depth 1 https://github.com/nmnGo/inframan-website.git inframan-restore
cd inframan-restore
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local homepage](http://127.0.0.1:8000/), [Features](http://127.0.0.1:8000/features/) and [Core concepts](http://127.0.0.1:8000/docs/get-started/concepts/). Stop the preview with Ctrl+C.

Deploy the **contents of `dist/`** at the web root. The snapshot includes the rendered HTML, search index, fonts, scripts, styles, sitemap and referenced media. No build step is needed to restore it. Enable directory indexes and serve `404.html` for missing paths. Keep the existing HTTPS redirect from www to the apex domain, preserving paths and query strings.

The separate CRM, unreferenced hosting media, DNS records, TLS configuration, provider-injected scripts and credentials are outside this public-site backup. Preserve any separate routes such as `/crm/` when deploying to shared hosting. The hosting project ID in `.openai/hosting.json` refers to the original site.

## Edit and rebuild

To develop from the snapshot, create a branch with `git switch -c website-update`. For ongoing development, start from the latest `main` instead. Use Python 3.12 and the pinned syntax highlighter.

```sh
python3 -m venv ../inframan-venv
. ../inframan-venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build-content.py
python scripts/seo.py
git diff --check
```

Keep the checked-in `dist/` directory in place. It contains source assets and retained pages used by the generator. Edit homepage sections in `content/home.html`, documentation in `content/docs/`, navigation and footer in `scripts/build-content.py`, and documentation layouts in `scripts/manual_docs.py`. Shared styles and browser scripts live in `dist/`. Run `python scripts/seo.py --write` when changing routes, then repeat validation. Commit both source and regenerated output.

The snapshot validation found 146 indexable pages, including 80 documentation routes, and checked 18,292 local references. A rebuild from the tag should leave `git status --short` empty. The older Node.js architecture in `WEBSITE_BUILD_SPEC.md` is historical.
