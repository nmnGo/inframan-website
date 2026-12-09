#!/usr/bin/env python3
"""Render editorial/product content, shared navigation, blog, and RSS. No dependencies."""
import html
import json
import math
import re
from datetime import date, datetime, time
from pathlib import Path
import xml.etree.ElementTree as ET
from email.utils import format_datetime
from urllib.parse import urlencode
from zoneinfo import ZoneInfo
from manual_docs import render_manual

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
ORIGIN = 'https://getinframan.online'
PUBLICATION_ZONE = ZoneInfo('Asia/Kolkata')
GOOGLE_TAG = '''<!-- Google Tag Manager -->
<script>
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({'gtm.start': Date.now(), event: 'gtm.js'});
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KHB7TK94"></script>
<!-- End Google Tag Manager -->'''
PAGES = json.loads((ROOT / 'content/pages.json').read_text())
PRICING = json.loads((ROOT / 'content/pricing.json').read_text())
ARTICLES = json.loads((ROOT / 'content/articles.json').read_text())
FAQS = json.loads((ROOT / 'content/faq.json').read_text())
pricing_rates = {rate['id']: rate for rate in PRICING['rates']}
compute = pricing_rates['vcpu']
memory = pricing_rates['ram']
for item in FAQS:
    if item['id'] == 'pricing':
        item['answer'] = item['answer'].format(
            vcpu_month=compute['monthly'], ram_month=memory['monthly']
        )

ARTICLES = [json.loads(path.read_text()) for path in sorted((ROOT / 'content/posts').glob('*.json'))] + ARTICLES
BLOG_TOPICS = {
    'Bring your own cloud': 'BYOC & cloud strategy',
    'Cloud strategy': 'BYOC & cloud strategy',
    'Kubernetes': 'Kubernetes & platform engineering',
    'Platform engineering': 'Kubernetes & platform engineering',
    'Deployment': 'Kubernetes & platform engineering',
    'Cloud costs': 'Cloud costs & FinOps',
    'FinOps': 'Cloud costs & FinOps',
    'Cloud automation': 'Cloud automation & AI',
    'Automation': 'Cloud automation & AI',
    'AI infrastructure': 'Cloud automation & AI',
    'Cloud migration': 'Cloud migration',
    'Security': 'Security & operations',
    'Security & operations': 'Security & operations',
}
LABELS = {f"/{p['slug']}/":p['label'] for p in PAGES}
LABELS.update({'/pricing/':'Pricing','/faq/':'Frequently asked questions','/features/':'Features','/architecture/':'Architecture','/roadmap/':'Roadmap','/managed-cloud/':'Managed cloud','/cloud-automation/':'Cloud automation','/for-engineering-leaders/':'For engineering leaders','/how-to-connect/':'Deployment quickstart','/blog/':'Engineering blog','/book-a-demo/':'Book a demo'})
LABELS.update({'/docs/': 'Documentation', '/no-marketing/': 'Plaintext briefing', '/compare/': 'Compare your options', '/privacy/': 'Privacy Policy', '/terms/': 'Terms of Service', '/changelog/': 'Changelog'})
LABELS.update({f"/blog/{article['slug']}/": article['title'] for article in ARTICLES})
LABELS.update({
    f"/docs/{chapter['slug']}/": chapter['title']
    for chapter in json.loads((ROOT / 'content/docs/reference/index.json').read_text())
})
today = datetime.now(PUBLICATION_ZONE).date()
for a in ARTICLES:
    a['category'] = BLOG_TOPICS[a['category']]
    a['published'] = a.get('published')
    published = date.fromisoformat(a['published']) if a['published'] else None
    modified = date.fromisoformat(a['modified']) if a.get('modified') else published
    if (published and published > today) or (modified and (modified > today or published and modified < published)):
        raise ValueError(f"{a['slug']}: check the recorded publication and modification dates")
    text = ' '.join(re.sub('<[^>]*>', ' ', s['html']) for s in a['sections'])
    a['words'] = len(text.split())
    a['minutes'] = max(1, math.ceil(a['words'] / 200))
ARTICLES.sort(key=lambda article: article['published'] or '', reverse=True)

def esc(value):
    return html.escape(str(value), quote=True)

def link(url, text, cls=''):
    extra = ' target="_blank" rel="noopener"' if url.startswith('https://') else ''
    return f'<a href="{esc(url)}" class="{cls}"{extra}>{text}</a>'

def brand():
    return '<a class="brand" href="/" aria-label="Inframan home"><span class="brand-wordmark">Inframan</span></a>'

def mode_link(path):
    if path == '/no-marketing/':
        return '<a class="nav-mode" href="/">Full website</a>'
    return '<a class="nav-mode" href="/no-marketing/">2-minute briefing</a>'

HIGHLIGHTS = (
    '<aside class="header-highlights" aria-label="Platform highlights">'
    '<div class="header-highlight-window"><div class="header-highlight-track"><div class="header-highlight-group">'
    '<span>Use MCP with Claude or Cursor</span>'
    '<span>Kubernetes in your AWS or Google Cloud account</span>'
    '<span>Deploy to EKS or GKE from GitHub</span>'
    '<span>In-cluster metrics, logs, and traces</span>'
    '</div></div></div>'
    '<a href="/docs/">Docs <span aria-hidden="true">→</span></a>'
    '<button class="header-highlights-toggle" type="button" aria-label="Pause announcements" hidden></button>'
    '</aside>'
)

def header(path):
    if path == '/no-marketing/':
        return HIGHLIGHTS + '<header class="site-header"><nav class="frame nav briefing-nav" aria-label="Main navigation">'+brand()+mode_link(path)+'</nav></header>'
    product_items = [
        ('/platform/', 'Platform', 'Run Kubernetes and CI/CD in your AWS or Google Cloud account'),
        ('/application-deployment/', 'Deployment', 'Build, scan and roll out releases from GitHub'),
        ('/observability/', 'Observability', 'Inspect release metrics, logs and traces in your cloud'),
        ('/cloud-cost-optimization/', 'Cost Optimization', 'Compare scaling options and right-size workloads'),
        ('/ai-devops/', 'AI & MCP', 'Connect Claude or Cursor and inspect cluster state'),
        ('/trust/', 'Security & Trust', 'Review cloud permissions, identity and audit coverage'),
        ('/features/', 'Features & Cloud Parity', 'Explore platform capabilities by cloud provider'),
    ]
    dropdown_links = ''.join(
        f'<li><a href="{url}"><strong>{esc(title)}</strong><span>{esc(meta)}</span></a></li>'
        for url, title, meta in product_items
    )
    dropdown = (
        '<div class="nav-dropdown">'
        '<button type="button" class="nav-dropdown-trigger" aria-expanded="false" aria-controls="nav-product-menu">'
        '<span>Product</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
        '</button>'
        f'<ul id="nav-product-menu" class="nav-dropdown-menu" hidden>{dropdown_links}</ul>'
        '</div>'
    )
    center_links = ''
    for url, label in [('/compare/', 'Compare'), ('/pricing/', 'Pricing'), ('/docs/', 'Docs'), ('/blog/', 'Blog')]:
        active = path == url or (url != '/pricing/' and path.startswith(url))
        current = ' aria-current="page"' if active else ''
        center_links += f'<a href="{url}"{current}>{label}</a>'
    actions = (
        '<div class="header-actions">'
        '<a class="btn secondary btn-header" href="/book-a-demo/">Book a walkthrough</a>'
        '<a class="btn primary btn-header nav-cta" href="https://dashboard.inframan.cloud/login">Staging sign-in</a>'
        '<button class="menu-toggle" type="button" aria-controls="navlinks" aria-expanded="false" aria-label="Open navigation"><span aria-hidden="true">☰</span></button>'
        '</div>'
    )
    return (
        HIGHLIGHTS + '<header class="site-header"><nav class="frame nav" aria-label="Main navigation">'
        + brand() + '<div class="navlinks" id="navlinks">' + dropdown + center_links
        + '<div class="mobile-nav-cta"><a class="btn secondary" href="/book-a-demo/">Book a walkthrough</a><a class="btn primary" href="https://dashboard.inframan.cloud/login">Staging sign-in</a></div></div>'
        + actions + '</nav></header>'
    )


def booking_header():
    return HIGHLIGHTS + '<header class="site-header"><nav class="frame booking-nav" aria-label="Booking navigation">'+brand()+'<a class="booking-home-link" href="/">← Back to website</a>'+'</nav></header>'

def footer(extra=""):
    groups = [
        ('Platform', [
            ('/platform/', 'Platform overview'), ('/features/', 'Features and cloud parity'),
            ('/architecture/', 'Architecture'), ('/aws/', 'AWS EKS'), ('/google-cloud/', 'Google Cloud GKE'),
            ('/application-deployment/', 'Application deployment'), ('/kubernetes-management/', 'Kubernetes management'),
            ('/observability/', 'Observability'), ('/cloud-cost-optimization/', 'Cloud cost optimization'),
            ('/ai-devops/', 'AI and MCP'), ('/pricing/', 'Pricing'),
        ]),
        ('Compare and use cases', [
            ('/compare/', 'Compare operating models'), ('/compare/porter/', 'Inframan vs Porter'),
            ('/compare/qovery/', 'Inframan vs Qovery'), ('/compare/northflank/', 'Inframan vs Northflank'),
            ('/compare/heroku/', 'Heroku alternative'), ('/compare/railway/', 'Railway alternative'),
            ('/compare/render/', 'Render alternative'), ('/compare/flightcontrol-zeet-alternative/', 'Flightcontrol and Zeet alternatives'),
            ('/compare/self-hosted-paas-vs-byoc/', 'Self-hosted PaaS or BYOC Kubernetes'), ('/managed-cloud/', 'Managed cloud'),
            ('/cloud-automation/', 'Cloud automation'), ('/for-engineering-leaders/', 'For engineering leaders'),
            ('/blog/first-devops-hire-or-automation/', 'First DevOps hire or automation'),
        ]),
        ('Developers and docs', [
            ('/docs/', 'Documentation'), ('/docs/quickstart/', 'Quickstart'),
            ('/docs/deployment-walkthrough/', 'Deployment walkthrough'), ('/docs/api/', 'REST API reference'),
            ('/docs/troubleshooting/', 'Troubleshooting'), ('/docs/migrate/', 'Migration guides'),
            ('/docs/get-started/cli/', 'CLI'), ('/docs/get-started/sdk/', 'Go SDK'),
            ('/llms.txt', 'llms.txt'), ('/agents.md', 'agents.md'),
            ('/changelog/', 'Changelog'), ('/roadmap/', 'Roadmap'),
        ]),
        ('Company and trust', [
            ('/about/', 'About Inframan'), ('/trust/', 'Trust center'),
            ('/security/', 'Security and IAM'), ('/no-marketing/', '2-minute briefing'),
            ('/faq/', 'FAQ'), ('/how-to-connect/', 'Staging setup'), ('/book-a-demo/', 'Book a walkthrough'),
            ('/blog/', 'Engineering blog'), ('/blog/feed.xml', 'RSS feed'),
            ('/privacy/', 'Privacy policy'), ('/terms/', 'Terms of service'),
            ('https://www.linkedin.com/company/inframan-hq/', 'LinkedIn'),
        ]),
    ]
    body = ''.join('<div class="footer-column"><span class="mono">'+name+'</span><ul>'+''.join('<li>'+link(u,esc(t))+'</li>' for u,t in items)+'</ul></div>' for name,items in groups)
    return '<footer class="site-footer"><div class="wrap"><div class="footer-grid"><div class="footer-brand-col">'+brand()+'<p>Cloud operations, connected. Engineering time, protected.</p><a class="footer-email" href="mailto:naman@inframan.cloud">naman@inframan.cloud</a></div>'+body+'</div>'+extra+'<div class="footer-bottom"><span>© <span id="year">2026</span> Inframan Private Limited · Single-Tenant BYOC Platform for AWS &amp; Google Cloud</span><span>Singasandra, Bengaluru, India</span></div></div></footer>'

def head(path, title, description, crumbs, article=None, listing=False):
    url = ORIGIN + path
    theme = 'dark'
    theme_color = '#1F1633'
    social_image = ORIGIN + (article.get('socialImage', '/assets/inframan-social.png') if article else '/assets/inframan-social.png')
    social_alt = article.get('socialAlt', 'Inframan: managed cloud and cloud automation in your own account') if article else 'Inframan: managed cloud and cloud automation in your own account'
    org = {'@type':'Organization','@id':ORIGIN+'/#organization','name':'Inframan Private Limited','url':ORIGIN+'/','logo':{'@type':'ImageObject','url':ORIGIN+'/assets/inframan-logo.png','width':193,'height':193},'email':'naman@inframan.cloud'}
    org.update({
        'alternateName': 'Inframan',
        'disambiguatingDescription': 'The developer platform that provisions Kubernetes and runs release tooling in a customer’s AWS or Google Cloud account.',
        'sameAs': ['https://www.linkedin.com/company/inframan-hq/', 'https://github.com/inframan-tech'],
        'description': 'Bring-your-own-cloud Kubernetes and CI/CD software for teams running AWS EKS or Google Kubernetes Engine.',
        'knowsAbout': ['Bring your own cloud', 'Kubernetes', 'CI/CD', 'Observability'],
    })
    web = {'@type':'WebSite','@id':ORIGIN+'/#website','name':'Inframan','url':ORIGIN+'/','publisher':{'@id':org['@id']},'inLanguage':'en'}
    page = {'@type':'WebPage','@id':url+'#webpage','url':url,'name':title,'description':description,'isPartOf':{'@id':web['@id']},'publisher':{'@id':org['@id']},'inLanguage':'en','breadcrumb':{'@id':url+'#breadcrumb'},'primaryImageOfPage':{'@type':'ImageObject','url':ORIGIN+'/assets/inframan-social.png','width':1200,'height':630}}
    breadcrumb = {'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':i+1,'name':name,'item':ORIGIN+u} for i,(u,name) in enumerate([('/','Inframan')]+crumbs)]}
    graph = [org,web,page,breadcrumb]
    page['primaryImageOfPage']['url'] = social_image
    if not crumbs:
        page.pop('breadcrumb')
        graph = [org,web,page]
    if path.startswith('/docs/') and path != '/docs/':
        guide_id = url + '#guide'
        page['mainEntity'] = {'@id': guide_id}
        graph.append({
            '@type': 'TechArticle', '@id': guide_id, 'headline': title.split(' | ')[0],
            'description': description, 'url': url,
            'mainEntityOfPage': {'@id': page['@id']}, 'author': {'@id': org['@id']},
            'publisher': {'@id': org['@id']}, 'inLanguage': 'en'
        })
    faq_items = {'/faq/': FAQS, '/pricing/': PRICING['faq']}.get(path)
    if path == '/ai-devops/':
        assistant_page = next(item for item in PAGES if item['slug'] == 'ai-devops')
        faq_items = [
            {'id': f'assistant-question-{index}', 'question': question, 'answer': answer}
            for index, (question, answer) in enumerate(assistant_page['faq'], start=1)
        ]
    if faq_items:
        page['@type'] = ['WebPage', 'FAQPage']
        page['mainEntity'] = [
            {'@type': 'Question', '@id': f"{url}#{item['id']}", 'name': item['question'],
             'acceptedAnswer': {'@type': 'Answer', 'text': item['answer']}}
            for item in faq_items
        ]
    if path == '/about/':
        org['founder'] = [
            {'@type': 'Person', 'name': 'Prakhar Gupta', 'jobTitle': 'Co-founder and CEO'},
            {'@type': 'Person', 'name': 'Naman Goyal', 'jobTitle': 'Co-founder and COO'},
        ]
    if path in ('/', '/pricing/'):
        platform_id = ORIGIN + '/#platform'
        graph.append({
            '@type': 'SoftwareApplication',
            '@id': platform_id,
            'name': 'Inframan',
            'applicationCategory': 'DeveloperApplication',
            'operatingSystem': 'AWS EKS and Google Kubernetes Engine',
            'description': org['description'],
            'url': ORIGIN + '/',
            'publisher': {'@id': org['@id']},
            'offers': {
                '@type': 'Offer',
                'url': ORIGIN + '/pricing/',
                'description': 'Metered platform usage. Cloud provider infrastructure is billed separately.',
                'priceSpecification': [{
                    '@type': 'UnitPriceSpecification',
                    'price': rate['monthly'],
                    'priceCurrency': 'USD',
                    'billingDuration': 'P1M',
                    'unitText': rate['unit'],
                } for rate in PRICING['rates']],
            },
        })
        if path == '/':
            page['mainEntity'] = {'@id': platform_id}
    if article:
        graph.append({'@type':'BlogPosting','@id':url+'#article','headline':article['title'],'description':description,'url':url,'mainEntityOfPage':{'@id':page['@id']},'author':{'@id':org['@id']},'publisher':{'@id':org['@id']},'articleSection':article['category'],'wordCount':article['words'],'inLanguage':'en','image':[social_image]})
        if article['published']:
            graph[-1]['datePublished'] = article['published']
        if article.get('modified'):
            graph[-1]['dateModified'] = article['modified']
    if article and article.get('variant') == 'field-guide':
        page['mainEntity'] = {'@id': url + '#article'}
        graph[-1]['abstract'] = article['dek']
        graph[-1]['hasPart'] = [
            {'@type': 'WebPageElement', 'name': section['title'], 'url': url + '#' + section['id']}
            for section in article['sections']
        ]
    if listing:
        graph.append({'@type':'ItemList','name':'Inframan engineering articles','itemListElement':[{'@type':'ListItem','position':i+1,'url':ORIGIN+'/blog/'+a['slug']+'/','name':a['title']} for i,a in enumerate(ARTICLES)]})
    metas = {'og:site_name':'Inframan','og:type':'article' if article else 'website','og:url':url,'og:title':title,'og:description':description,'og:image':ORIGIN+'/assets/inframan-social.png','og:image:width':'1200','og:image:height':'630','og:image:alt':'Inframan: managed cloud and cloud automation in your own account','twitter:card':'summary_large_image','twitter:title':title,'twitter:description':description,'twitter:image':ORIGIN+'/assets/inframan-social.png','twitter:image:alt':'Inframan: managed cloud and cloud automation in your own account'}
    metas.update({'og:image':social_image,'twitter:image':social_image,'og:image:alt':social_alt,'twitter:image:alt':social_alt})
    metahtml = ''.join(f'<meta '+('property' if k.startswith('og:') else 'name')+f'="{k}" content="{esc(v)}">' for k,v in metas.items())
    if article:
        metahtml += f'<meta property="article:section" content="{esc(article["category"])}">'
        if article['published']:
            metahtml += f'<meta property="article:published_time" content="{article["published"]}">'
        if article.get('modified'):
            metahtml += f'<meta property="article:modified_time" content="{esc(article["modified"])}">'
    schema = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,separators=(',',':'))
    robots = 'noindex,follow' if path == '/no-marketing/' else 'index,follow,max-image-preview:large'
    content_styles = '' if path.startswith('/docs/') or path == '/book-a-demo/' else '<link rel="stylesheet" href="/content.css">'
    return f'''<!doctype html><html lang="en" data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(description)}"><meta name="robots" content="{robots}"><meta name="theme-color" content="{theme_color}"><link rel="canonical" href="{url}"><link rel="icon" type="image/png" sizes="193x193" href="/assets/inframan-logo.png"><link rel="alternate" type="application/rss+xml" title="Inframan engineering blog" href="/blog/feed.xml"><link rel="stylesheet" href="/theme.css">{content_styles}<script src="/site.js" defer></script>{metahtml}<script type="application/ld+json">{schema}</script></head><body><a class="skip" href="#main">Skip to content</a>{booking_header() if path == '/book-a-demo/' else header(path)}'''

def breadcrumb(items):
    return '<nav class="breadcrumb" aria-label="Breadcrumb">'+link('/','Inframan')+''.join('<span aria-hidden="true">/</span>'+ (link(u,esc(t)) if u else f'<span>{esc(t)}</span>') for u,t in items)+'</nav>'

def cards(items):
    return '<div class="intent-grid">'+''.join('<a class="intent-card" href="'+esc(u)+'"><span class="mono">'+esc(k)+'</span><h3>'+esc(t)+'</h3><p>'+esc(c)+'</p><span class="intent-link">'+esc(label)+' <span aria-hidden="true">↗</span></span></a>' for k,t,c,u,label in items)+'</div>'

def related_pages(urls):
    return '<div class="related-pages">'+''.join(link(u,esc(('Pricing FAQ' if u == '/faq/#pricing' else LABELS.get(u,u)))+' <span aria-hidden="true">↗</span>') for u in urls)+'</div>'

def cta(title, copy, secondary='/how-to-connect/', secondary_label='Read the quickstart'):
    return '<section class="section section-edge landing-cta"><h2>'+esc(title)+'</h2><p>'+esc(copy)+'</p><div class="actions">'+link('/book-a-demo/','Book a walkthrough','btn primary')+link(secondary,secondary_label,'btn')+'</div></section>'

def write(path, value):
    target = DIST / path.lstrip('/') / 'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(value,encoding='utf-8')

diagrams = {name: (ROOT / f'content/diagrams/{name}.html').read_text()
            for name in ('architecture', 'release', 'telemetry')}
page_diagrams = {'/application-deployment/': 'release', '/observability/': 'telemetry'}


def add_product_css(page_head, extra=''):
    return page_head.replace('</head>', '<link rel="stylesheet" href="/product.css">' + extra + '</head>')


for p in PAGES:
    path = '/'+p['slug']+'/'
    body = '<main class="frame" id="main"><section class="section section-edge landing-intro">'+breadcrumb([(None,p['label'])])+'<p class="kicker mono">'+p['kicker']+'</p><h1>'+p['headline']+'</h1><p class="landing-lead">'+esc(p['lead'])+'</p><div class="actions">'+link('/book-a-demo/','Review your setup →','btn primary')+link('/how-to-connect/','Read the quickstart ↗','btn')+'</div></section>'
    body += '<section class="section section-edge"><div class="content-intro"><h2>'+p['introTitle']+'</h2><div class="editorial-copy">'+''.join('<p>'+esc(t)+'</p>' for t in p['intro'])+'</div></div></section>'
    product_head = head(path, p['title'], p['description'], [(path, p['label'])])
    if path in page_diagrams:
        product_head = add_product_css(product_head)
        body += '<section class="section diagram-section">' + diagrams[page_diagrams[path]] + '</section>'
    if path == '/platform/':
        body += '<section class="section section-edge"><div class="related-pages">' + link('/features/', 'Browse platform features') + link('/architecture/', 'See how the platform fits together') + '</div></section>'
    body += (
        '<section class="section section-edge"><div class="section-intro">'
        '<h2>' + esc(p.get('cardsTitle', 'What you can do')) + '</h2></div>' + cards(p['cards']) + '</section>'
    )
    if p['slug'] in ('platform','application-deployment'):
        body += '<section class="section section-edge content-screen"><div class="section-intro"><p class="kicker mono">INSIDE THE PRODUCT</p><h2>A release you can <em>follow.</em></h2></div><figure><div class="content-screen-viewport"><img src="/assets/docs/release-run.webp" srcset="/assets/docs/release-run-640.webp 640w, /assets/docs/release-run.webp 1120w" sizes="(max-width: 700px) 660px, (max-width: 1300px) 85vw, 1090px" decoding="async" alt="Inframan console showing generate pipeline, build image, scan image, sign image, and deploy stages" width="1120" height="700" loading="lazy"></div><figcaption class="mono">Actual Inframan console · Deployment pipeline</figcaption></figure></section>'
    body += '<section class="section section-edge"><div class="section-intro"><p class="kicker mono">A PRACTICAL FIRST STEP</p><h2>' + p.get('stepsTitle', 'Evaluate with <em>a real workload.</em>') + '</h2></div><ol class="numbered-steps">'+''.join('<li><h3>'+esc(t)+'</h3><p>'+esc(c)+'</p></li>' for t,c in p['steps'])+'</ol></section>'
    body += '<section class="section section-edge"><div class="section-intro"><p class="kicker mono">BEFORE YOU START</p><h2>Your questions, <em>answered.</em></h2></div><div class="faq-list">'+''.join('<details'+(f' id="assistant-question-{i + 1}"' if path == '/ai-devops/' else '')+(' open' if i==0 else '')+'><summary>'+esc(q)+'</summary><p>'+esc(a)+'</p></details>' for i,(q,a) in enumerate(p['faq']))+'</div><div class="related-heading mono">KEEP EXPLORING</div>'+related_pages(p['related'])+'</section>'
    body += cta(p['cta'],p['ctaCopy'])+'</main>'
    write(path, product_head + body + footer() + '</body></html>')

def cover_image(article, sizes, *, lazy=False, decorative=False):
    cover = article['cover']
    responsive = ''
    if cover.endswith('.webp'):
        stem = cover.removesuffix('.webp')
        sources = [(stem + '-640.webp', 640), (cover, 1200)]
        medium = stem + '-800.webp'
        if (DIST / medium.lstrip('/')).is_file():
            sources.insert(1, (medium, 800))
        srcset = ', '.join(f'{path} {width}w' for path, width in sources)
        responsive = f' srcset="{esc(srcset)}" sizes="{esc(sizes)}"'
    alt = '' if decorative else article['socialAlt']
    priority = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return (
        f'<img src="{esc(cover)}"{responsive} width="1200" height="630" alt="{esc(alt)}" '
        f'decoding="async" {priority}>'
    )

def article_date(value, *, abbreviated=False):
    if not value:
        return ''
    day = datetime.fromisoformat(value)
    month = day.strftime('%b' if abbreviated else '%B')
    return f'<time datetime="{esc(value)}">{day.day} {month} {day.year}</time>'


def article_card(a, *, featured=False):
    cover = '<div class="blog-card-image">' + cover_image(
        a, '(max-width: 700px) 92vw, (max-width: 1000px) 44vw, 380px',
        lazy=True, decorative=True
    ) + '</div>' if a.get('cover') else ''
    card_date = article_date(a['published'], abbreviated=True)
    return (
        '<article class="blog-card"' + (' hidden data-featured-card' if featured else '') +
        ' data-article data-category="' + esc(a['category']) +
        '" data-search="' + esc(a['seoTitle'] + ' ' + a['description']) + '">'
        '<a href="/blog/' + esc(a['slug']) + '/">' + cover +
        '<div class="blog-card-top"><span class="mono">' + esc(a['category']) + '</span>' + card_date +
        '</div><h3>' + esc(a['title']) + '</h3><p>' + esc(a['dek']) +
        '</p><div class="blog-card-bottom"><span class="mono">' + str(a['minutes']) +
        ' MIN READ</span></div></a></article>'
    )

new_guides = [article for article in ARTICLES if article.get('editorial')]
home_featured = next(article for article in new_guides if article['slug'] == 'deploy-ai-api-to-production')
featured = next(article for article in ARTICLES if article['slug'] == 'prove-a-byoc-cloud-migration')
categories = sorted({a['category'] for a in ARTICLES}, key=str.casefold)
filters = ''.join(
    f'<option value="{esc(category)}">{esc(category)}</option>'
    for category in categories
)
featured_image = cover_image(featured, '(max-width: 700px) 92vw, (max-width: 1300px) 47vw, 600px', decorative=True)
featured_url = '/blog/' + featured['slug'] + '/'
featured_date = article_date(featured['published'])
path = '/blog/'
body = f"""
<main class="frame blog-main" id="main">
  <section class="section blog-intro">
    <div class="blog-intro-grid">
      <h1>Inframan <em>Blog</em></h1>
      <p class="landing-lead">Field notes for engineers who deploy, scale and pay for cloud infrastructure.</p>
    </div>
  </section>
  <section class="section blog-feature-section" id="blog-feature-section" aria-labelledby="featured-title">
    <a class="blog-feature" href="{featured_url}">
      <div class="blog-feature-copy">
        <p class="kicker mono">Featured · {esc(featured['category'])}</p>
        <h2 id="featured-title">{esc(featured['title'])}</h2>
        <p>{esc(featured['dek'])}</p>
        <span class="feature-link">Read article <span aria-hidden="true">→</span></span>
        <div class="mono feature-meta">{featured_date} · {featured['minutes']} min read</div>
      </div>
      <div class="blog-feature-image">{featured_image}</div>
    </a>
  </section>
  <section class="section blog-library" aria-labelledby="library-title">
    <div class="blog-library-heading">
      <h2 id="library-title">All articles</h2>
      <div class="journal-tools" id="journal-tools" hidden>
        <select id="blog-topic" aria-label="Filter articles by topic" data-legacy-topics="{esc(json.dumps(BLOG_TOPICS))}"><option value="All">All topics</option>{filters}</select>
        <input id="blog-search" type="search" aria-label="Search articles" placeholder="Search articles" autocomplete="off">
      </div>
    </div>
    <p class="journal-status" id="blog-result-count" role="status" aria-live="polite"></p>
    <div class="blog-grid" id="blog-results">{''.join(article_card(a, featured=a is featured) for a in ARTICLES)}</div>
    <button type="button" class="btn secondary blog-more" id="blog-more" aria-controls="blog-results" hidden>Show more articles</button>
    <div class="blog-empty" id="blog-empty" hidden><h3>No articles match that search.</h3>
      <button type="button" class="btn" id="blog-reset">Clear search and filters</button>
    </div>
    <div class="blog-rss"><a href="/blog/feed.xml">Follow the blog with RSS</a></div>
  </section>
</main>
"""
write(
    path,
    head(path, 'Inframan Blog | DevOps, Cloud & Engineering Guides',
         'Practical Inframan guides to deploying AI applications, cloud automation, Kubernetes, BYOC, and cloud cost optimization.',
         [(path, 'Blog')], listing=True)
    + body + footer() + '<script src="/blog.js" defer></script></body></html>'
)

for a in ARTICLES:
    path = '/blog/'+a['slug']+'/'
    published_date = article_date(a['published'])
    variant = a.get('variant','')
    kicker = a['category']
    separator = '<span aria-hidden="true">·</span>'
    byline = separator.join(part for part in (
        '<a href="/about/">Inframan team</a>', published_date, f'<span>{a["minutes"]} min read</span>'
    ) if part)
    body = '<main class="frame '+esc(variant)+'" id="main"><header class="section section-edge article-header">'+breadcrumb([('/blog/','Blog'),(None,a['category'])])+'<p class="kicker mono">'+esc(kicker)+'</p><h1>'+esc(a['title'])+'</h1><p class="article-dek">'+esc(a['dek'])+'</p><div class="article-meta">'+byline+'</div></header>'
    if a.get('editorial'):
        body = body.removesuffix('</header>') + '<p class="article-shortcuts"><a href="#' + esc(a['sections'][0]['id']) + '">Jump to the steps</a></p></header>'
    if a.get('diagram'):
        diagram = '/assets/blog/' + esc(a['diagram'])
        figure = (
            '<figure class="article-cover article-architecture" aria-describedby="architecture-caption">'
            '<picture>'
            f'<source media="(max-width: 640px)" srcset="{diagram}-mobile.svg" width="390" height="861">'
            f'<img src="{diagram}.svg" width="1120" height="574" alt="{esc(a["socialAlt"])}" fetchpriority="high">'
            '</picture>'
            '<figcaption id="architecture-caption">GitHub, the console, the CLI and AI assistants reach the role-checked API. '
            'Cloud workers act through identities you create in your own account, and the monitoring stack sends alerts back to the API. '
            + link('/docs/get-started/how-it-works/', 'Official architecture guide') + '</figcaption>'
            '</figure>'
        )
        body = body.removesuffix('</header>') + figure + '</header>'
    elif a.get('cover'):
        figure = '<figure class="article-cover">' + cover_image(a, '(max-width: 1300px) 92vw, 1200px') + '</figure>'
        body = body.removesuffix('</header>') + figure + '</header>'
    toc_links = ''.join(link('#'+s['id'],esc(s['title'])) for s in a['sections'])
    toc = '<nav class="desktop-toc" aria-label="On this page"><p class="mono">IN THIS ARTICLE</p>'+toc_links+'</nav>'
    if variant:
        toc += '<details class="mobile-toc"><summary>In this guide</summary><nav aria-label="Article contents">'+toc_links+'</nav></details>'
    body += '<div class="section section-edge article-layout"><aside class="article-sidebar">'+toc+'<a class="article-back mono" href="/blog/">All articles</a></aside><article class="article-body" aria-label="'+esc(a['title'])+'">'+''.join('<section id="'+s['id']+'"><h2>'+esc(s['title'])+'</h2>'+s['html']+'</section>' for s in a['sections'])
    body += '<div class="article-product"><p>' + esc(a['productCopy']) + '</p>'
    if a['product'] not in ('/how-to-connect/', '/how-to-connect/#staging', '/book-a-demo/'):
        body += link(a['product'], esc(a['productLabel']))
    body += '<div class="article-actions">' + link('/how-to-connect/#staging', 'Read the staging guide', 'btn primary') + link('/book-a-demo/', 'Book a demo', 'btn secondary') + '</div></div></article></div>'
    related = [next(item for item in ARTICLES if item['slug']==s) for s in a['related']]
    body += '<section class="section section-edge"><div class="section-intro"><h2>Related articles</h2></div><div class="blog-grid blog-grid-related">'+''.join(article_card(r) for r in related)+'</div></section>'
    body += '</main>'
    article_head = head(path,a['seoTitle'],a['description'],[('/blog/','Blog'),(path,a['title'])],article=a)
    if variant and variant != 'field-guide':
        article_head = article_head.replace('</head>','<link rel="stylesheet" href="/incident-guide.css"></head>')
    write(path,article_head+body+footer()+'</body></html>')

FEATURE_DOCS = {'kubernetes-in-your-cloud': '/docs/provision/create-infrastructure/',
 'managed-platform-services': '/docs/provision/landing-zone/',
 'cloud-account-checks': '/docs/provision/cloud-accounts/',
 'managed-postgres': '/docs/provision/add-ons/postgresql/',
 'postgres-backups': '/docs/provision/add-ons/postgresql/',
 'run-view': '/docs/deploy/builds/',
 'immutable-revisions': '/docs/deploy/revisions/',
 'traffic-splits': '/docs/deploy/revisions/',
 'instant-rollback': '/docs/deploy/revisions/',
 'automatic-https-addresses': '/docs/deploy/domains/',
 'event-driven-autoscaling': '/docs/optimize/autoscaling/',
 'scale-to-zero': '/docs/optimize/scale-to-zero/',
 'metrics-logs-traces': '/docs/monitor/overview/',
 'request-metrics': '/docs/monitor/metrics/',
 'alerts': '/docs/monitor/alerts/',
 'notifications': '/docs/monitor/notifications/',
 'monitoring-retention': '/docs/monitor/monitoring-stack/',
 'custom-alerts': '/docs/monitor/custom-alerts/',
 'native-cloud-pricing': '/docs/get-started/billing/',
 'business-hours': '/docs/optimize/business-hours/',
 'karpenter-on-gke': '/docs/provision/node-pools/',
 'right-sizing-pull-requests': '/docs/optimize/right-sizing/',
 'image-scanning': '/docs/secure/vulnerabilities/',
 'daily-rescans': '/docs/secure/vulnerabilities/',
 'signed-images': '/docs/deploy/builds/',
 'service-cloud-identities': '/docs/secure/workload-identity/',
 'secrets-never-in-history': '/docs/secure/secrets/',
 'zero-trust': '/docs/secure/network/',
 'mcp-server': '/docs/get-started/ai-assistants/',
 'agent-permissions': '/docs/secure/ai-assistants/',
 'agent-playbook': '/docs/get-started/ai-assistants/',
 'investigations': '/docs/monitor/investigations/',
 'agent-templates': '/docs/agents/examples/'}

def render_feature_catalogue():
    catalogue = json.loads((ROOT / 'content/features.json').read_text())
    groups = catalogue['groups']
    features = catalogue['features']
    def filter_chips(name, label, options):
        chips = ''.join(
            f'<label class="feature-chip"><input type="radio" name="{name}" value="{value}"'
            + (' checked' if not value else '') + f'><span>{esc(text)}</span></label>'
            for value, text in options
        )
        return f'<fieldset class="feature-filter"><legend>{label}</legend>{chips}</fieldset>'

    filters = (
        '<div class="feature-toolbar" id="feature-catalogue" hidden><form data-feature-filters aria-label="Filter features">'
        + filter_chips('cloud', 'Cloud', [('', 'All clouds'), ('gcp', 'Google Cloud'), ('aws', 'AWS')])
        + filter_chips('group', 'Pillar', [('', 'All pillars')] + [(group['id'], group['name']) for group in groups])
        + filter_chips('status', 'Status', [('', 'Any status'), ('available', 'Available'), ('beta', 'Beta')])
        + '<div class="feature-filter-footer"><p id="feature-results" role="status"></p>'
        + '<button type="reset" class="feature-reset">Clear filters</button></div></form></div>'
        + '<p class="feature-empty" id="feature-empty" hidden>No features match these filters.</p>'
    )
    intro = '''<section class="section product-intro" aria-labelledby="features-title">
      <h1 id="features-title">Inframan <em>platform features</em></h1>
      <p>Find the capabilities you need to provision Kubernetes, ship releases, and run services in your own AWS or Google Cloud account.</p>
      <div class="product-actions"><a href="/architecture/" class="btn primary">See the architecture</a><a href="/roadmap/" class="btn">See the roadmap</a></div>
    </section>'''
    sections = []
    for group in groups:
        group_id = group['id']
        cards = []
        for name, summary, slug, status, cloud, scope in features[group_id]:
            providers = 'AWS · Google Cloud' if cloud == 'aws gcp' else 'Google Cloud'
            qualifiers = providers + (' · ' + scope if scope else '')
            url = FEATURE_DOCS[slug]
            cards.append(f'''<article class="catalog-card" data-feature data-status="{status}" data-cloud="{cloud}">
              <div class="catalog-meta"><span class="catalog-tag">{status.title()}</span><span>{esc(qualifiers)}</span></div>
              <h3><a href="{url}">{esc(name)}</a></h3>
              <p>{esc(summary)}</p>
            </article>''')
        sections.append(f'''<section id="{group_id}" class="feature-group" data-feature-group="{group_id}" aria-labelledby="{group_id}-title">
          <div class="feature-group-heading"><div><h2 id="{group_id}-title">{esc(group["name"])}</h2><p>{esc(group["summary"])}</p></div>
          <a href="{group["route"]}">{esc(group["link"])}</a></div>
          <div class="catalog-cards">{''.join(cards)}</div>
        </section>''')
    full = '<p class="feature-full"><a href="/docs/">Read the product documentation</a></p>'
    return intro + '<div class="section catalog-section">' + filters + ''.join(sections) + full + '</div>'


def faq_accordion(items=FAQS):
    entries = []
    for item in items:
        if item.get('questionLink'):
            entries.append(
                f'<div class="site-faq-item" id="{esc(item["id"])}">'
                f'<a class="site-faq-question" href="{esc(item["href"])}">{esc(item["question"])}</a>'
                f'<div class="site-faq-answer"><p>{esc(item["answer"])}</p></div></div>'
            )
            continue
        more = link(item['href'], esc(item['label'])) if 'href' in item else ''
        entries.append(
            f'<details class="site-faq-item" name="inframan-faq" id="{item["id"]}">'
            f'<summary>{esc(item["question"])}</summary><div class="site-faq-answer">'
            f'<p>{esc(item["answer"])}</p>{more}</div></details>'
        )
    return '<div class="site-faq-list">' + ''.join(entries) + '</div>'


def render_faq():
    return (
        '<section class="section product-faq site-faq-layout" aria-labelledby="faq-title">'
        '<h1 id="faq-title">Frequently asked questions</h1>' + faq_accordion() + '</section>'
    )


def monthly_fee(vcpu, ram):
    return vcpu * compute['monthly'] + ram * memory['monthly']


def render_pricing():
    rates = []
    controls = []
    for rate in PRICING['rates']:
        rate_id = esc(rate['id'])
        unit = esc(rate['unit'])
        rates.append(f'''
        <div class="pricing-rate">
          <dt>{esc(rate["label"])}</dt>
          <dd><strong>${rate["monthly"]}</strong><span>per {unit} / month</span></dd>
        </div>''')
        controls.append(f'''
        <div class="pricing-control">
          <div class="pricing-control-head">
            <label for="pricing-{rate_id}">{unit}</label>
            <input id="pricing-{rate_id}" type="number" inputmode="decimal" min="0" max="1000000" step="any"
              value="{rate["default"]}" data-monthly-rate="{rate["monthly"]}" aria-describedby="pricing-help">
          </div>
          <input id="pricing-{rate_id}-range" type="range" min="0" max="{rate["scale"]}" step="0.1"
            value="{rate["default"]}" aria-label="Adjust {unit}">
        </div>''')
    features = ''.join(f'<li>{esc(feature)}</li>' for feature in PRICING['features'])
    default_workload = (compute['default'], memory['default'])
    default_total = monthly_fee(*default_workload)
    presets = []
    for vcpu, ram in (default_workload, (8, 16), (16, 32)):
        selected = 'true' if (vcpu, ram) == default_workload else 'false'
        presets.append(f'<button type="button" class="btn pricing-preset" data-vcpu="{vcpu}" '
                       f'data-ram="{ram}" aria-pressed="{selected}">{vcpu} vCPU / {ram} GB · '
                       f'${monthly_fee(vcpu, ram):,}/mo</button>')
    template = (ROOT / 'content/pricing.html').read_text()
    return (template.replace('<!-- PRICING_RATES -->', ''.join(rates))
            .replace('<!-- PRICING_PRESETS -->', '\n        '.join(presets))
            .replace('<!-- PRICING_FEATURES -->', features)
            .replace('        <!-- PRICING_INPUTS -->', ''.join(controls).lstrip('\n'))
            .replace('<!-- PRICING_TOTAL -->', f'${default_total:,.2f}')
            .replace('<!-- PRICING_FAQ -->', faq_accordion(PRICING['faq'])))


pricing_head = head(
    '/pricing/', 'Inframan Pricing | Metered vCPU and RAM',
    'See Inframan’s metered rates for vCPU and RAM and estimate your monthly platform fee. AWS and Google Cloud infrastructure is billed separately.',
    [('/pricing/', 'Pricing')]
)
pricing_head = pricing_head.replace('</head>', '<link rel="stylesheet" href="/pricing.css"><script src="/pricing.js" defer></script></head>')
write('/pricing/', pricing_head + '<main class="frame pricing-page" id="main">' + render_pricing()
      + '</main>' + footer() + '</body></html>')


product_pages = {
    '/faq/': ('FAQ', 'Inframan FAQ | Deployment, Pricing and Cloud Ownership',
              'Get answers about what Inframan does, what you can deploy, how pricing works, and where your code and data live.'),
    '/features/': ('Features', 'Inframan Features | BYOC DevOps, CI/CD and Kubernetes',
                   'Browse Inframan features for AWS and Google Cloud, from Kubernetes provisioning and CI/CD to observability, security, and the MCP server.'),
    '/architecture/': ('Architecture', 'Inframan Architecture | Control Plane, AWS and Google Cloud',
                       'See how the Inframan control plane connects to your AWS or Google Cloud account, how Git releases ship, and where logs, metrics, and traces live.'),
    '/roadmap/': ('Roadmap', 'Inframan Product Roadmap | Upcoming Platform Features',
                  'Follow upcoming Inframan platform features, including pipeline triggers, deployment approvals, traffic controls, and agent workflows.'),
    '/trust/': ('Trust and security', 'Trust and Security Review | Inframan',
                'Review cloud account permissions, sign-in, operational responsibilities and data handling before connecting a staging environment.'),
    '/privacy/': ('Privacy Policy', 'Privacy Policy | Inframan Private Limited',
                  'Where your workloads, secrets, images, and telemetry live in your AWS or Google Cloud account, and what the Inframan control plane stores.'),
    '/terms/': ('Terms of Service', 'Terms of Service | Inframan Private Limited',
                'Operational and commercial boundary for Inframan Private Limited BYOC deployments, metered billing, and liability scope.'),
    '/changelog/': ('Changelog', 'Changelog | Inframan Platform Releases',
                    'Shipped platform capabilities across AWS EKS, Google Cloud GKE, CI/CD, observability, deterministic self-healing, and MCP.'),
}
for path, (label, title, description) in product_pages.items():
    slug = path.strip('/')
    if slug == 'features':
        body = render_feature_catalogue()
    elif slug == 'faq':
        body = render_faq()
    else:
        body = (ROOT / f'content/{slug}.html').read_text()
    for diagram_id, diagram in diagrams.items():
        body = body.replace(f'<!-- {diagram_id.upper()}_DIAGRAM -->', diagram)
    product_head = head(path, title, description, [(path, label)])
    extra = '<script src="/product.js" defer></script>' if slug == 'features' else ''
    write(path, add_product_css(product_head, extra) + '<main class="frame product-page" id="main">'
          + breadcrumb([(None, label)]) + body + '</main>' + footer() + '</body></html>')

comparison_pages = {
    'northflank': ('Inframan vs Northflank', 'Compare BYOC workload placement, node pool requirements and staging capacity.'),
    'qovery': ('Inframan vs Qovery', 'Evaluate pull request previews, release revisions and application isolation.'),
    'heroku': ('Inframan vs Heroku', 'Compare Heroku dynos with containers running in your own Kubernetes cluster.'),
    'porter': ('Inframan vs Porter', 'Compare cloud support, permissions and operational workflows for two BYOC platforms.'),
    'railway': ('Inframan vs Railway', 'Compare deployment rollback, configuration recovery and traffic controls.'),
    'render': ('Inframan vs Render', 'Compare service addresses, readiness checks and traffic during a deployment.'),
    'flightcontrol-zeet-alternative': ('Flightcontrol and Zeet Alternative', 'Compare Flightcontrol, Ravion, Zeet and Inframan, then plan a side-by-side release on EKS or GKE.'),
    'self-hosted-paas-vs-byoc': ('Self-Hosted PaaS vs BYOC Kubernetes', 'Compare Coolify, Dokploy and Inframan on workload placement, operating effort, and the costs of a staging migration.'),
}
for slug, (title, description) in comparison_pages.items():
    path = f'/compare/{slug}/'
    LABELS[path] = title
    page_head = head(path, title + ' | Deployment platform comparison', description,
                     [('/compare/', 'Compare platforms'), (path, title)])
    body = (ROOT / f'content/comparisons/{slug}.html').read_text()
    write(path, add_product_css(page_head) + '<main class="frame product-page" id="main">'
          + body + '</main>' + footer() + '</body></html>')

compare_head = add_product_css(head(
    '/compare/', 'DIY Kubernetes or a BYOC Platform? | Inframan',
    'Compare building your Kubernetes platform, choosing BYOC, or using hosted PaaS. Review ownership, recurring work, and the cost model.',
    [('/compare/', 'Compare your options')]
))
write('/compare/', compare_head + '<main class="frame product-page" id="main">'
      + (ROOT / 'content/compare.html').read_text() + '</main>' + footer() + '</body></html>')

docs_paths = render_manual(ROOT, ORIGIN, head, footer, write)


def assistant_links():
    providers = json.loads((ROOT / 'content/assistant-prompts.json').read_text())
    links = []
    copy_prompt = next(provider['prompt'] for provider in providers if provider['id'] == 'copy')
    for provider in providers:
        if provider['id'] == 'copy':
            continue
        name = esc(provider['name'])
        url = provider['url'] + '?' + urlencode({'q': provider['prompt']})
        action = f'Ask {name} about Inframan (opens in a new tab)'
        links.append(
            f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer" aria-label="{action}">'
            f'<span class="assistant-mark"><img src="/assets/assistants/{esc(provider["icon"])}" width="20" height="20" alt="" loading="lazy" decoding="async"></span>'
            f'<span>{name}</span></a>'
        )
    return (
        '<details class="footer-assistants">'
        '<summary>Ask AI about Inframan</summary>'
        '<div class="assistant-links">' + ''.join(links) +
        '<button class="assistant-copy" type="button" data-copy-prompt>'
        '<span class="assistant-mark" aria-hidden="true"><span class="assistant-copy-icon"></span></span>'
        '<span data-copy-label aria-live="polite">Copy prompt</span></button></div>'
        '<div class="assistant-fallback" hidden>'
        '<label for="assistant-prompt">Copy the selected prompt</label>'
        f'<textarea id="assistant-prompt" rows="5" readonly>{esc(copy_prompt)}</textarea></div>'
        '</details>'
    )


# A concise homepage leads to detailed pages rather than repeating them.
home_head = head(
    '/', 'Inframan | BYOC Kubernetes and CI/CD for AWS and Google Cloud',
    'Deploy from GitHub to Amazon EKS or Google Kubernetes Engine in your own cloud account. Follow each build, inspect release telemetry and control traffic between revisions.',
    []
)
home_head = home_head.replace('</head>','<link rel="stylesheet" href="/home.css"><script src="/home-spec.js" defer></script></head>')
home = ((ROOT / 'content/home.html').read_text()
        .replace('{{vcpu_rate}}', str(compute['monthly']))
        .replace('{{ram_rate}}', str(memory['monthly']))
        .replace('{{home_estimate}}', f'${monthly_fee(2, 4):,.2f}'))
write('/', home_head + home + footer() + '</body></html>')

booking_assets = '<link rel="stylesheet" href="/booking-page.css"><script src="/booking.js" defer></script>'
booking_widget = (ROOT/'content/booking-widget.html').read_text()

# Share the calendar and its invitation flow between the two entry points.
book_head = head('/book-a-demo/','Book an Inframan Demo | Choose Your Preferred Time','Choose a preferred time for a 30-minute Inframan walkthrough. Review your cloud setup, explore the platform, and plan a practical first rollout.',[('/book-a-demo/','Book a demo')])
book_head = book_head.replace('</head>',booking_assets+'</head>')
book_footer = '<footer class="frame booking-footer"><span>INFRAMAN PRIVATE LIMITED · 30-MINUTE WALKTHROUGH</span><div class="booking-contact-links" aria-label="Contact Inframan"><a href="mailto:naman@inframan.cloud">naman@inframan.cloud</a><a href="https://www.linkedin.com/company/inframan-hq/" target="_blank" rel="noopener">LinkedIn ↗</a></div></footer>'
write('/book-a-demo/',book_head+'<main class="frame booking-page" id="main">'+booking_widget+'</main>'+book_footer+'</body></html>')

briefing_path = '/no-marketing/'
briefing_head = head(briefing_path, 'Inframan | No-marketing Product Briefing',
    'See the cloud operations problem Inframan solves, how deployments work in your AWS or Google Cloud account, and book a walkthrough.', [(briefing_path, '2-minute briefing')])
briefing_head = briefing_head.replace('</head>',booking_assets+'<link rel="stylesheet" href="/briefing.css"></head>')
briefing = (ROOT/'content/briefing.html').read_text()
briefing_widget = booking_widget.replace('<h1>Let’s talk about<br><em>your cloud.</em></h1>', '<h3>30-minute video call</h3>')
write(briefing_path,briefing_head+briefing.replace('<!-- BOOKING_WIDGET -->',briefing_widget)+book_footer+'</body></html>')

# Keep all retained pages on the same navigational system. Preserve their content.
generated = {'index.html','book-a-demo/index.html','no-marketing/index.html'} | {p['slug']+'/index.html' for p in PAGES} | {path.strip('/')+'/index.html' for path in product_pages} | {path.strip('/')+'/index.html' for path in docs_paths}
for target in DIST.rglob('*.html'):
    if target.is_relative_to(DIST / 'crm'):
        continue
    text = target.read_text()
    relative = target.relative_to(DIST).as_posix()
    path = '/' if relative == 'index.html' else '/'+target.parent.relative_to(DIST).as_posix()+'/'
    if relative in generated or relative.startswith('blog/'):
        continue
    text = re.sub(r'(?:<aside class="header-highlights"[^>]*>.*?</aside>\s*)?(?:<div class="marquee-strip".*?</div>\s*</div>\s*)?<header class="site-header">.*?</header>',lambda m:header(path),text,count=1,flags=re.S)
    text = re.sub(r'<footer\b.*?</footer>',lambda m:footer(),text,count=1,flags=re.S)
    if 'href="/content.css"' not in text:
        text = text.replace('</head>','<link rel="stylesheet" href="/content.css"><link rel="alternate" type="application/rss+xml" title="Inframan engineering blog" href="/blog/feed.xml"></head>')
    target.write_text(text)

for target in DIST.rglob('*.html'):
    if target.is_relative_to(DIST / 'crm'):
        continue
    text = target.read_text()
    text = text.replace('href="/#contact"','href="/book-a-demo/"').replace('href="#contact"','href="/book-a-demo/"')
    # Refresh retained pages as well as generated ones without duplicating the container.
    text = re.sub(r'<!-- Google Tag Manager -->.*?<!-- End Google Tag Manager -->', '', text, flags=re.S)
    text = text.replace('</head>', GOOGLE_TAG + '</head>', 1)
    text = text.replace('content="#0a0a0a"', 'content="#1F1633"').replace('content="#211632"', 'content="#1F1633"').replace('content="#faf7ff"', 'content="#1F1633"')
    text = text.replace('data-theme="light"', 'data-theme="dark"')
    text = re.sub(r'<link rel="preload" href="/assets/fonts/[^>]*>', '', text)
    font_preloads = '<link rel="preload" href="/assets/fonts/geist-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
    preload_anchor = '<link rel="stylesheet"' if '<link rel="stylesheet"' in text else '</head>'
    text = text.replace(preload_anchor, font_preloads + preload_anchor, 1)
    if ('data-screen=' in text or 'data-workflow=' in text) and 'src="/tours.js"' not in text:
        text = text.replace('</head>', '<script src="/tours.js" defer></script></head>')
    if 'href="/brand.css"' not in text:
        text = text.replace('</head>', '<link rel="stylesheet" href="/brand.css"></head>')
    if target.is_relative_to(DIST / 'blog') and 'href="/journal.css"' not in text:
        text = text.replace('</head>', '<link rel="stylesheet" href="/journal.css"></head>')
    target.write_text(text)

rss = ET.Element('rss',{'version':'2.0'})
channel = ET.SubElement(rss,'channel')
for tag,val in [('title','Inframan engineering blog'),('link',ORIGIN+'/blog/'),('description','Practical guides to cloud automation, delivery, Kubernetes, and BYOC.'),('language','en')]:
    ET.SubElement(channel,tag).text = val
for a in ARTICLES:
    item = ET.SubElement(channel,'item')
    url = ORIGIN+'/blog/'+a['slug']+'/'
    for tag,val in [('title',a['title']),('link',url),('guid',url),('description',a['dek']),('category',a['category'])]:
        ET.SubElement(item,tag).text = val
    if a['published']:
        publication = datetime.combine(date.fromisoformat(a['published']), time.min, PUBLICATION_ZONE)
        ET.SubElement(item, 'pubDate').text = format_datetime(publication)
ET.indent(rss,space='  ')
ET.ElementTree(rss).write(DIST/'blog/feed.xml',encoding='utf-8',xml_declaration=True)
llms = '''# Inframan

> Inframan is a bring-your-own-cloud (BYOC) DevOps platform for AWS and Google Cloud. It provisions Kubernetes and operates the gateway, CI/CD, and monitoring inside the customer’s cloud account.

## Product and resources

'''
resource_details = {
    '/': 'Product overview and an interactive Git-to-production deployment pipeline.',
    '/docs/': 'Complete visual product manual for provisioning, deployment, monitoring, security, optimization, and agents.',
    '/features/': 'Capabilities by pillar, cloud provider, and release status.',
    '/architecture/': 'Control plane, cloud boundary, deployment flow, and in-cluster observability diagrams.',
    '/roadmap/': 'Product work in development and planned next.',
    '/pricing/': 'Metered vCPU and RAM rates, monthly fee calculator, and separate AWS or Google Cloud charges.',
    '/compare/': 'Compare DIY Kubernetes, Inframan BYOC, and hosted PaaS operating models.',
    '/faq/': 'Buyer questions about setup, deployments, pricing, permissions, AI assistants, and offboarding.',
    '/security/': 'Cloud permissions, secret handling, and responsibilities.',
    '/trust/': 'Cloud identity scope, audit coverage, network boundaries, and security contact.',
    '/privacy/': 'Data residency in your cloud account vs. control plane storage and retention.',
    '/terms/': 'BYOC operational boundary, commercial metering, and liability scope.',
    '/changelog/': 'Shipped capabilities across AWS EKS, GCP GKE, CI/CD, observability, self-healing, and MCP.',
}
for path, label in [('/', 'Overview')] + list(LABELS.items()):
    if path.startswith('/docs/') and path != '/docs/':
        continue
    summary = f": {resource_details[path]}" if path in resource_details else ''
    llms += f'- [{label}]({ORIGIN}{path}){summary}\n'
llms += f'\n- [Full documentation export]({ORIGIN}/llms-full.txt)\n- [AI assistant quick reference]({ORIGIN}/SKILL.md)\n'
llms += '\n## Documentation chapters\n\n'
for chapter in json.loads((DIST / 'docs/search-index.json').read_text()):
    if chapter['path'] != '/docs/':
        chapter_url = ORIGIN + chapter['path']
        llms += f'- [{chapter["title"]}]({chapter_url}): {chapter["description"]} [Markdown]({chapter_url}index.md).\n'
llms += '\n## AI assistant entry\n- Setup and boundaries: https://getinframan.online/agents.md\n- Read the instance-specific MCP resource inframan://instructions before acting.\n'
llms += '\n## Metered pricing (USD)\n'
for rate in PRICING['rates']:
    llms += f'- {rate["label"]}: ${rate["monthly"]} per {rate["unit"]} per month.\n'
llms += '\n## Frequently asked questions\n\n'
for item in FAQS:
    llms += f'### {item["question"]}\n\n{item["answer"]}\n\n'
llms += '\n## Engineering guides\n'
for a in ARTICLES:
    llms += f'- [{a["title"]}]({ORIGIN}/blog/{a["slug"]}/)\n'
llms += '\n## Boundaries\n- Workloads and the observability stack run in the customer cloud account.\n- The cloud provider bills underlying resources; the platform fee is separate.\n- Confirm provider, region, workload compatibility, permissions, and support scope before rollout.\n- Unfamiliar incidents and architecture decisions require engineering judgment.\n- Documentation: https://getinframan.online/docs/\n- Contact: naman@inframan.cloud\n'
(DIST/'llms.txt').write_text(llms)
agent_rates = '\n'.join(
    f"- {rate['label']}: ${rate['monthly']} per {rate['unit']} per month."
    for rate in PRICING['rates']
)
agent_guide = (ROOT / 'content/agents.md').read_text()
(DIST / 'agents.md').write_text(agent_guide.replace('<!-- METERED_RATES -->', agent_rates))
(DIST / 'SKILL.md').write_text(
    '---\nname: inframan\n'
    'description: Use the Inframan docs and your instance’s approved MCP connection for Kubernetes and CI/CD workflows.\n'
    '---\n\n' + agent_guide.replace('<!-- METERED_RATES -->', agent_rates),
    encoding='utf-8',
)

print(json.dumps({'product_pages_rendered':len(PAGES),'blog_articles_rendered':len(ARTICLES),'article_word_counts':{a['slug']:a['words'] for a in ARTICLES},'blog_rss_items':len(ARTICLES)}))
