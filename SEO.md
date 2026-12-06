# Inframan technical SEO

Canonical site: https://getinframan.online/

## Before publishing

Run from the site checkout:

```sh
python3 scripts/build-content.py
python3 scripts/seo.py --write
```

This regenerates `dist/robots.txt` and `dist/sitemap.xml`, then validates the indexable pages. To check without writing, omit `--write`.

The content builder and SEO checker use only the Python standard library. The builder renders product pages, legal/changelog routes, 39 engineering articles, the blog listing, visual documentation chapters, shared navigation, and RSS from the content files. The SEO check validates unique titles and descriptions, one H1 per page, heading hierarchy, matching self-canonicals, complete sharing metadata and identity graphs, breadcrumb markup, local links and fragments, image alt attributes, crawl permissions, sitemap coverage, favicon shape, and the 404 configuration.

New standalone articles can be added in `content/posts/*.json`. Give each one its actual `published` date; older articles retain their original dates. The NGINX2Root article has a dedicated, original SVG/PNG sharing card. Rebuilding that optional asset uses `scripts/make-nginx-cover.py` with fontTools, Brotli, and CairoSVG; these are authoring dependencies, not browser dependencies.

Use `python3 scripts/check-links.py` after publishing to GET every unique HTTP destination in the site's anchor links, follow redirects, and check linked HTML fragments. Email links are explicit handoffs and are not sent by this check. Use `--external-only` before publication to check third-party links, or `--origin http://terminal.local:4173` to check a preview.

`SEO-KEYWORDS.md` records keyword intent, page/topic ownership, research sources, and the limits of the available data. No search-volume, ranking, or traffic increase is implied.

## Adding or changing a page

1. Give the page a distinct reader purpose and useful, original content.
2. Add an accurate title and description, one H1, and a canonical ending in `/`.
3. Keep Open Graph and Twitter metadata consistent with the actual page.
4. Include the organization, website, and page JSON-LD graph. Supporting pages also need a truthful breadcrumb trail.
5. Link it from an existing useful page and navigation where appropriate.
6. Run the SEO generator/check before packaging.

The generator includes every HTML page without `noindex`. It refuses external/missing canonicals. Do not add fake ratings, review counts, prices, certifications, or modification dates.

## Crawl and URL files

- `dist/robots.txt`: public pages and rendering assets are crawlable; declares the sitemap.
- `dist/sitemap.xml`: 146 canonical public URLs (marketing, legal/changelog, docs chapters, and engineering blog); no error pages or duplicate index aliases.
- `dist/blog/feed.xml`: RSS entries for 39 published articles, with individual publication dates.
- `dist/book-a-demo/index.html`: a dedicated booking destination. All current demo links point here. Previously shared homepage `#contact` links forward here in `site.js`; without JavaScript they reach a short CTA on the homepage.
- Clean page URL normalization is handled by the host. Production navigation confirms that an explicit `/managed-cloud/index.html` URL lands on `/managed-cloud/`.
- The live host serves robots.txt as text/plain and sitemap.xml as XML. Custom `_headers` and `_redirects` files were not applied by this Sites host; do not rely on those files here.
- `dist/404.html` plus `static.not_found_handling = "404-page"`: unknown routes must return an actual 404, with a useful way back to the site. Do not replace this with an automatic redirect to the homepage.

The supported `static.not_found_handling` manifest setting controls the deployed error route. The simple local preview server does not emulate every hosting rule. Check production paths after a configuration change. Use the standard plural `/robots.txt` endpoint.

## Structured data scope

Public pages describe Inframan's organization, website, platform, and the specific page. The platform is described as a Thing rather than claiming a Google SoftwareApplication rich result: no public qualifying price and review/rating data is available. Do not invent it. No FAQ rich-result eligibility is promised.

Blog articles additionally include BlogPosting data matching their visible headline, organization byline, publication date, image, and topic. The listing includes an ItemList. Reading time is calculated from article content. Keep dates accurate when adding or substantially updating articles.

## Account-level follow-up

- Point the `www` hostname at the intended site and redirect it permanently to the canonical apex. A path redirect file cannot fix DNS.
- Verify ownership in Google Search Console, inspect the canonical pages, and submit the sitemap.
- Review indexing, impressions, queries, clicks, and qualified meetings using real account data.
- Keep `https://getinframan.online/` canonical across product pages, documentation (`/docs/`), blog posts (`/blog/`), and JSON-LD without off-site `inframan.cloud` or Mintlify canonical references.

Do not insert invented Google/Bing verification strings, analytics IDs, or IndexNow keys. Do not add meta-keyword lists, keyword-stuffed pages, fake testimonials, or automatically generated thin landing pages.
