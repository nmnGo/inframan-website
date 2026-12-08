#!/usr/bin/env python3
"""Generate and validate the static site's crawl and metadata files.

Run: python3 scripts/seo.py --write
No third-party dependencies are required.
"""
import argparse
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse, urljoin
from urllib.robotparser import RobotFileParser

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'dist'
ORIGIN = 'https://getinframan.online'

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.title = ''
        self.in_title = False
        self.meta = {}
        self.ids = []
        self.h1_count = 0
        self.headings = []
        self.links = []
        self.assets = []
        self.images = []
        self.canonicals = []
        self.graphs = []
        self.times = []
        self.in_schema = False
        self.schema_buffer = ''
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.append(attrs['id'])
        if tag == 'title':
            self.in_title = True
        if tag == 'h1':
            self.h1_count += 1
        if re.fullmatch(r'h[1-6]', tag):
            self.headings.append(int(tag[1]))
        if tag == 'meta' and (key := attrs.get('name') or attrs.get('property')):
            if key in self.meta:
                raise ValueError(f'{self.path}: duplicate {key} metadata')
            self.meta[key] = attrs.get('content', '')
        if tag == 'a':
            self.links.append(attrs.get('href', ''))
        if tag in ('img', 'script') and attrs.get('src'):
            self.assets.append(attrs['src'])
        if tag in ('img', 'source'):
            self.assets.extend(candidate.split()[0] for candidate in attrs.get('srcset', '').split(',') if candidate.strip())
        if tag == 'img':
            self.images.append(attrs)
            self.assets.extend(attrs[key] for key in ('data-motion-src', 'data-poster') if attrs.get(key))
        if tag == 'time' and attrs.get('datetime'):
            self.times.append(attrs['datetime'])
        if tag == 'link':
            if attrs.get('rel') == 'canonical':
                self.canonicals.append(attrs['href'])
            if attrs.get('rel') in ('stylesheet', 'preload', 'icon'):
                self.assets.append(attrs['href'])
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_schema = True
            self.schema_buffer = ''

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_schema:
            self.schema_buffer += data

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag == 'script' and self.in_schema:
            self.graphs.append(json.loads(self.schema_buffer))
            self.in_schema = False

    @property
    def indexable(self):
        return 'noindex' not in self.meta.get('robots', '').lower()

    @property
    def canonical(self):
        return self.canonicals[0] if len(self.canonicals) == 1 else ''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate robots.txt and sitemap.xml before checking')
    args = parser.parse_args()
    errors = []
    pages = [Page(path) for path in sorted(PUBLIC.rglob('*.html'))]
    public_pages = [page for page in pages if page.indexable]
    canonical_urls = [page.canonical for page in public_pages]

    if args.write:
        if any(not url or urlparse(url).netloc != urlparse(ORIGIN).netloc for url in canonical_urls):
            raise ValueError('Refusing to generate a sitemap with invalid or external canonicals')
        ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
        ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
        sitemap = ET.Element(ns + 'urlset')
        for page in sorted(public_pages, key=lambda item: item.canonical):
            entry = ET.SubElement(sitemap, ns + 'url')
            ET.SubElement(entry, ns + 'loc').text = page.canonical
            modified = page.meta.get('article:modified_time')
            if modified:
                ET.SubElement(entry, ns + 'lastmod').text = modified
        ET.indent(sitemap, space='  ')
        ET.ElementTree(sitemap).write(PUBLIC / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
        (PUBLIC / 'robots.txt').write_text(
            '# Inframan public marketing website\n'
            '# Crawlable pages, styles, scripts, and images are allowed.\n'
            '# robots.txt controls crawling; it is not access control.\n'
            'User-agent: *\nAllow: /\n\n'
            f'Sitemap: {ORIGIN}/sitemap.xml\n', encoding='utf-8')

    titles = set()
    descriptions = set()
    parsed_pages = {page.path.resolve(): page for page in pages}
    reference_count = 0
    for page in pages:
        name = str(page.path.relative_to(PUBLIC))
        if page.indexable and page.h1_count != 1:
            errors.append(f'{name}: expected one H1, found {page.h1_count}')
        prev_heading = 0
        for level in page.headings:
            if prev_heading and level > prev_heading + 1:
                errors.append(f'{name}: skipped heading level h{prev_heading} -> h{level}')
                break
            prev_heading = level
        if len(page.ids) != len(set(page.ids)):
            errors.append(f'{name}: duplicate element IDs')
        if not page.title.strip():
            errors.append(f'{name}: missing title')
        if not page.indexable:
            continue
        if len(page.canonicals) != 1:
            errors.append(f'{name}: expected exactly one canonical')
        relative = page.path.relative_to(PUBLIC)
        expected_path = '/' if relative == Path('index.html') else '/' + str(relative.parent).replace('\\', '/') + '/'
        if page.canonical != ORIGIN + expected_path:
            errors.append(f'{name}: canonical does not match the preferred page URL')
        if page.title in titles:
            errors.append(f'{name}: duplicate page title')
        titles.add(page.title)
        description = page.meta.get('description', '')
        if not description or description in descriptions:
            errors.append(f'{name}: missing or duplicate description')
        descriptions.add(description)
        required = ('og:title', 'og:description', 'og:url', 'og:image', 'og:site_name', 'twitter:card', 'twitter:title', 'twitter:description', 'twitter:image', 'twitter:image:alt')
        for key in required:
            if not page.meta.get(key):
                errors.append(f'{name}: missing {key}')
        if page.meta.get('og:url') != page.canonical:
            errors.append(f'{name}: social URL does not match canonical')
        if not page.graphs:
            errors.append(f'{name}: missing identity and page schema')
        nodes = [node for graph in page.graphs for node in graph.get('@graph', [])]
        types = {kind for node in nodes for kind in (
            node['@type'] if isinstance(node.get('@type'), list) else [node.get('@type')]
        )}
        if not {'Organization', 'WebSite', 'WebPage'}.issubset(types):
            errors.append(f'{name}: incomplete identity graph')
        if name != 'index.html' and 'BreadcrumbList' not in types:
            errors.append(f'{name}: missing breadcrumb schema')
        for node in nodes:
            if node.get('@type') in ('AggregateRating', 'Review', 'Offer'):
                errors.append(f'{name}: unverified commercial or review metadata')
            if node.get('@type') == 'BlogPosting':
                published = node.get('datePublished')
                if published != page.meta.get('article:published_time') or (published and published not in page.times):
                    errors.append(f'{name}: article publication date differs between metadata and the page')
                if node.get('url') != page.canonical or not node.get('headline'):
                    errors.append(f'{name}: incomplete article URL or headline')
                if not node.get('author') or not node.get('publisher') or not node.get('image'):
                    errors.append(f'{name}: incomplete article attribution or image')
        for image in page.images:
            if 'alt' not in image:
                errors.append(f'{name}: image missing alternative text')
            for dimension in ('width', 'height'):
                if not re.fullmatch(r'[1-9][0-9]*', image.get(dimension, '')):
                    errors.append(f'{name}: image missing intrinsic {dimension}: {image.get("src", "")}')
        for ref in page.links + page.assets:
            parsed = urlparse(ref)
            if parsed.scheme and parsed.scheme not in ('http', 'https'):
                continue
            if parsed.netloc and parsed.netloc != urlparse(ORIGIN).netloc:
                continue
            reference_count += 1
            if parsed.netloc or parsed.path.startswith('/'):
                target = PUBLIC / parsed.path.lstrip('/')
            else:
                target = page.path.parent / parsed.path
            if not parsed.path:
                target = page.path
            if target.is_dir():
                target /= 'index.html'
            if not target.is_file():
                errors.append(f'{name}: missing local target {ref}')
                continue
            if parsed.fragment and target.suffix == '.html':
                other = parsed_pages.get(target.resolve())
                if not other or unquote(parsed.fragment) not in other.ids:
                    errors.append(f'{name}: missing anchor {ref}')

    # Pages must be discoverable by following real HTML links from the homepage.
    by_url = {page.canonical:page for page in public_pages}
    visited = set()
    pending = [ORIGIN + '/']
    while pending:
        url = pending.pop()
        if url in visited or url not in by_url:
            continue
        visited.add(url)
        for ref in by_url[url].links:
            parsed = urlparse(urljoin(url,ref))
            target = parsed._replace(query='',fragment='').geturl()
            if target in by_url and target not in visited:
                pending.append(target)
    for url in set(by_url) - visited:
        errors.append(f'Orphan page: {url}')

    # Font/image references inside CSS must exist as well as HTML assets.
    for stylesheet in PUBLIC.rglob('*.css'):
        for ref in re.findall(r'url\([\'\"]?([^\)\'\"]+)',stylesheet.read_text()):
            if ref.startswith('data:') or urlparse(ref).netloc:
                continue
            target = PUBLIC / ref.lstrip('/') if ref.startswith('/') else stylesheet.parent / ref
            if not target.is_file():
                errors.append(f'{stylesheet.name}: missing CSS asset {ref}')

    robot = RobotFileParser()
    robot.parse((PUBLIC / 'robots.txt').read_text().splitlines())
    crawl_agents = ('Googlebot', 'Bingbot', 'Googlebot-Image', 'OAI-SearchBot', 'ChatGPT-User', '*')
    for bot in crawl_agents:
        for url in canonical_urls + [ORIGIN + '/theme.css', ORIGIN + '/site.js', ORIGIN + '/assets/inframan-logo.png']:
            if not robot.can_fetch(bot, url):
                errors.append(f'robots.txt blocks {bot} from {url}')
    if robot.site_maps() != [ORIGIN + '/sitemap.xml']:
        errors.append('robots.txt has an incorrect sitemap reference')
    sitemap_urls = [node.text for node in ET.parse(PUBLIC / 'sitemap.xml').findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    if set(sitemap_urls) != set(canonical_urls) or len(sitemap_urls) != len(set(sitemap_urls)):
        errors.append('Sitemap must contain each canonical public page exactly once')
    config = json.loads((ROOT / '.openai/hosting.json').read_text())
    if config['static'].get('not_found_handling') != '404-page' or not (PUBLIC / '404.html').exists():
        errors.append('Missing real 404-page configuration')
    if next(page for page in pages if page.path.name == '404.html').indexable:
        errors.append('404 page must not be indexed')
    logo = (PUBLIC / 'assets/inframan-logo.png').read_bytes()
    width, height = struct.unpack('>II', logo[16:24])
    if width != height or width < 48:
        errors.append('Brand favicon must be square and at least 48 px')
    report = {'indexable_pages': len(public_pages), 'sitemap_urls': len(sitemap_urls), 'pages_reachable_from_home': len(visited), 'local_references_checked': reference_count, 'robot_agents_checked': len(crawl_agents), 'errors': errors}
    print(json.dumps(report, indent=2))
    return 1 if errors else 0

if __name__ == '__main__':
    sys.exit(main())
