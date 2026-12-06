#!/usr/bin/env python3
"""Check every HTTP destination from the static site's anchor links.

Local targets/assets/fragments are checked by seo.py. This command additionally
GETs each unique linked URL against a preview or production origin, follows
redirects, and verifies linked HTML fragments. No credentials are used.
"""
import argparse
import concurrent.futures
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urldefrag, urljoin, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener


class Redirect308Handler(HTTPRedirectHandler):
    """Handle HTTP 308 Permanent Redirects missing in Python 3.9 stdlib."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if code == 308 and req.get_method() in ('GET', 'HEAD'):
            return super().redirect_request(req, fp, 307, msg, headers, newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)

    http_error_308 = HTTPRedirectHandler.http_error_302


OPENER = build_opener(Redirect308Handler)

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = 'https://getinframan.online'

class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.ids = set()
        self.title = ''
        self.in_title = False
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'title':
            self.in_title = True
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.title += data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--origin', default=CANONICAL)
    parser.add_argument('--external-only', action='store_true')
    args = parser.parse_args()
    origin = args.origin.rstrip('/')
    destinations = {}
    mailto = set()
    for path in (ROOT/'dist').rglob('*.html'):
        relative = path.relative_to(ROOT/'dist').as_posix()
        page_path = '/' if relative == 'index.html' else '/'+relative.removesuffix('index.html')
        for href in Document(path.read_text()).links:
            parsed = urlparse(href)
            if parsed.scheme == 'mailto':
                mailto.add(parsed.path)
                continue
            if parsed.scheme and parsed.scheme not in ('http','https'):
                continue
            absolute = urljoin(CANONICAL+page_path,href)
            base,fragment = urldefrag(absolute)
            internal = urlparse(base).netloc == urlparse(CANONICAL).netloc
            if internal and args.external_only: continue
            fetch_url = origin+base[len(CANONICAL):] if internal else base
            destinations.setdefault(fetch_url,set()).add(unquote(fragment))

    def check(item):
        url,fragments = item
        try:
            request = Request(url,headers={'User-Agent':'Inframan-Link-Check/1.0','Accept':'text/html,application/xml;q=0.9,*/*;q=0.8'})
            with OPENER.open(request, timeout=30) as response:
                data = response.read()
                final = response.geturl()
                document = Document(data.decode('utf-8',errors='replace')) if 'html' in response.headers.get('Content-Type','') else None
                missing = sorted(f for f in fragments if f and document and f not in document.ids)
                return {'url':url,'status':response.status,'final':final,'missing_fragments':missing}
        except Exception as exc:
            return {'url':url,'error':str(exc)}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check,sorted(destinations.items())))
    errors = [r for r in results if r.get('error') or r.get('missing_fragments') or r.get('status',200)>=400]
    print(json.dumps({'unique_http_destinations_checked':len(results),'email_handoffs':sorted(mailto),'errors':errors,'redirects':[{'from':r['url'],'to':r['final']} for r in results if r.get('final') and r['final']!=r['url']]},indent=2))
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(main())
