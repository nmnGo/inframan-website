import json
import re
from html import escape, unescape
from pathlib import Path

from html2text import HTML2Text
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound


GROUPS = {
    'get-started': ('Get started', 'Go from a cloud account to a working release.'),
    'provision': ('Provision', 'Set up accounts, clusters, node pools and add-ons.'),
    'deploy': ('Deploy', 'Build services and control which revision receives traffic.'),
    'api': ('API reference', 'Integrate with the REST API and use the live catalog for your instance.'),
    'troubleshooting': ('Troubleshooting', 'Diagnose provisioning, builds, domains and API errors.'),
    'migrate': ('Migration', 'Rehearse moving an existing service into your cloud account.'),
    'monitor': ('Monitor', 'Move from a symptom to the logs, metrics and traces behind it.'),
    'secure': ('Secure', 'Understand who can act, what access they have and where data lives.'),
    'optimize': ('Optimize', 'Manage resources, scaling and the cost of idle capacity.'),
    'agents': ('Agents', 'Configure how agents run, use tools and ask for approval.'),
}

FIRST = {
    'get-started': ['get-started', 'quickstart', 'deployment-walkthrough', 'get-started/how-it-works', 'get-started/concepts'],
    'provision': ['provision/overview', 'provision/cloud-accounts', 'provision/create-infrastructure', 'provision/landing-zone'],
    'deploy': ['deploy/overview', 'deploy/deployments', 'deploy/connect-github', 'deploy/create-application', 'deploy/revisions'],
    'monitor': ['monitor/overview', 'monitor/releases-and-activity', 'monitor/metrics', 'monitor/logs', 'monitor/traces'],
    'secure': ['secure/overview', 'secure/sign-in-and-roles', 'secure/ai-assistants'],
    'optimize': ['optimize/overview', 'optimize/autoscaling', 'optimize/scale-to-zero'],
    'agents': ['agents/overview', 'agents/connect-a-model', 'agents/runs-and-triggers'],
}

ICONS = {
    'repo': '<path d="M10 17 56 16l-1 34-44 1-1-34zM11 26l44-1M17 22h1m5 0h1M18 34l25-1m-25 7 20 1m-19 5 25-1"/>',
    'worker': '<path d="M15 22 52 21l-2 27-36 1 1-27zm18-1 1-8m-12 21h2m17-1h2m-19 9q7 4 17-1"/><circle cx="34" cy="10" r="3"/>',
    'cluster': '<path d="m32 10 22 13-1 24-21 13-22-13 1-24 21-13z"/><circle cx="23" cy="29" r="5"/><circle cx="41" cy="29" r="5"/><circle cx="32" cy="45" r="5"/>',
    'request': '<path d="M10 20 55 19l-1 30H11l-1-29zM11 21l21 17 22-18m-43 28 17-14m26 14L38 34"/>',
    'gateway': '<path d="M13 48V21l12-9 12 9v27m-16 0V28l4-4 4 4v20M9 49l46-1m-12-17h11m-5-4 5 4-5 4"/>',
    'id': '<path d="m10 19 45-1-1 33-43 1-1-33zm9 24q0-7 7-7t7 7m7-12 7-1m-7 7h7"/><circle cx="26" cy="30" r="4"/>',
    'cloud': '<path d="M16 48q-12 0-10-12 1-10 12-9 2-13 14-13 13 0 15 15 10-1 12 7 4 12-10 12H16z"/>',
    'box': '<path d="m12 22 21-10 20 10-1 27-19 10-20-10-1-27zm1 0 20 11 20-11m-20 11v25m-9-42 20 11"/>',
    'layer': '<path d="m8 24 25-12 23 12-23 12L8 24zm0 10 25 12 23-12m-48 10 25 12 23-12"/>',
    'trace': '<path d="M11 15h43M16 25l21-1m-9 11 22-1M16 45l31-1M11 15v34"/><circle cx="23" cy="25" r="2"/><circle cx="37" cy="35" r="2"/>',
    'stop': '<path d="m24 12 17-1 13 13-1 18-12 12-17-1-13-12V25l13-13zm-4 9 23 23"/>',
    'database': '<ellipse cx="32" cy="18" rx="19" ry="7"/><path d="M13 18v28c0 9 38 9 38 0V18M13 31c0 9 38 9 38 0"/>',
    'shield': '<path d="m32 10 20 8-2 23q-6 11-18 15-13-5-19-16l-1-22 20-8zm-9 23 6 6 13-15"/>',
    'flow': '<path d="M11 16h16v15h26m-42 18 16-1V31m19-6 7 6-7 6"/>',
    'meter': '<path d="M10 43a22 22 0 1 1 44 0H10zm8-2 2-3m12 1 8-12m8 14-2-4"/><circle cx="32" cy="40" r="2"/>',
    'clock': '<path d="M55 32a23 23 0 1 1-46 1 23 23 0 0 1 46-1zM33 18l-1 15 11 6"/>',
    'logs': '<path d="m14 11 34 1-1 43-34-1 1-43zm8 12 17-1m-17 8 18-1m-18 8 13-1m-13 8 17-1"/>',
}


def esc(value):
    return escape(value, quote=True)


def route(slug):
    return '/docs/' if slug == 'index' else f'/docs/{slug}/'


def topic_group(slug):
    return 'get-started' if slug in ('index', 'quickstart', 'deployment-walkthrough') else slug.split('/')[0]


def assemble_groups(entries):
    result = {}
    for group, (name, summary) in GROUPS.items():
        first = FIRST.get(group, [])
        members = [entry for entry in entries if entry['slug'] != 'index' and topic_group(entry['slug']) == group]
        members.sort(key=lambda entry: (first.index(entry['slug']), '') if entry['slug'] in first else (len(first), entry['slug']))
        result[group] = (name, summary, members)
    return result


def sidebar(groups, current):
    blocks = []
    for group, (title, _, members) in groups.items():
        opened = ' open' if group == topic_group(current) else ''
        links = ''.join(
            f'<li><a href="{route(entry["slug"])}"'
            + (' aria-current="page"' if current == entry['slug'] else '')
            + f'>{esc(entry["short"])}</a></li>'
            for entry in members
        )
        blocks.append(f'<details{opened}><summary>{esc(title)}</summary><ul>{links}</ul></details>')
    return (
        '<aside class="manual-sidebar"><details class="manual-navigation">'
        '<summary class="manual-navigation-toggle" aria-controls="chapter-navigation">Browse documentation</summary></details>'
        '<nav id="chapter-navigation" aria-label="Documentation chapters"><a class="manual-index-link" href="/docs/"'
        + (' aria-current="page"' if current == 'index' else '')
        + '>Documentation home</a><div class="manual-search" data-manual-search>'
        '<label for="manual-query">Search docs</label><input id="manual-query" type="search" placeholder="Search docs" autocomplete="off" aria-keyshortcuts="Control+k Meta+k" disabled><kbd>Ctrl K</kbd>'
        '<p role="status"></p><ul class="manual-search-results" hidden></ul></div>'
        + ''.join(blocks) + '</nav></aside>'
    )


def node_markup(node, number, active):
    icon, label = node
    state = ' class="sketch-active"' if number == active else ''
    drawing = ICONS[icon]
    return f'<li{state}><svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><g>{drawing}</g></svg><strong>{esc(label)}</strong></li>'


def diagram(slug, story):
    parts = []
    controls = []
    for index, view in enumerate(story['views']):
        current = 'true' if index == 0 else 'false'
        controls.append(f'<button type="button" data-sketch-view="{index}" aria-pressed="{current}">{esc(view["label"])}</button>')
        items = [node_markup(node, n, view['active']) for n, node in enumerate(view['nodes'])]
        edges = [f'<li class="sketch-edge"><span>{esc(edge)}</span><i aria-hidden="true"></i></li>' for edge in view['edges']]
        layout = view.get('layout', 'flow')
        if layout == 'fork':
            sequence = [items[0], '<li class="sketch-branches"><ul>' + ''.join(
                '<li><ol>' + edge + node + '</ol></li>' for edge, node in zip(edges, items[1:])
            ) + '</ul></li>']
        elif layout == 'merge':
            sequence = ['<li class="sketch-branches"><ul>' + ''.join(
                '<li><ol>' + node + edge + '</ol></li>' for node, edge in zip(items[:-1], edges)
            ) + '</ul></li>', items[-1]]
        else:
            sequence = [item for pair in zip(items, edges) for item in pair] + [items[-1]]
        hidden = ' hidden' if index else ''
        parts.append(
            f'<div class="sketch-panel" data-sketch-panel="{index}"{hidden}>'
            f'<ol class="sketch-flow sketch-{layout}">{"".join(sequence)}</ol>'
            f'<p><strong>{esc(view["label"])}.</strong> {esc(view["caption"])}</p></div>'
        )
    figure_id = 'figure-' + slug.replace('/', '-')
    return (
        f'<figure class="manual-sketch" data-sketch aria-labelledby="{figure_id}">'
        f'<figcaption id="{figure_id}">{esc(story["intro"])}</figcaption>'
        '<div class="sketch-controls" role="group" aria-label="Diagram scenarios" hidden>' + ''.join(controls) + '</div>'
        '<div aria-live="polite">' + ''.join(parts) + '</div></figure>'
    )


def headings(body):
    links = []
    for anchor, label in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, re.S):
        text = unescape(re.sub(r'<[^>]+>', '', label))
        links.append(f'<li><a href="#{esc(anchor)}">{esc(text)}</a></li>')
    return links


def all_headings(body):
    found = []
    for label in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', body, re.S):
        text = re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', label))).strip()
        if text:
            found.append(text)
    return found


def clean_body_text(body):
    stripped = re.sub(r'<details class="manual-source-diagram">.*?</details>', ' ', body, flags=re.S)
    stripped = re.sub(r'<[^>]+>', ' ', stripped)
    return re.sub(r'\s+', ' ', unescape(stripped)).strip()


def screenshot_media(body, sources):
    def attrs(match):
        origin, encoded_name = match.groups()
        name = unescape(encoded_name)
        width, height, variants = sources[name]
        options = ', '.join(f'{url} {size}w' for size, url in variants)
        shape = 'portrait' if width / height < .9 else 'wide' if width / height > 2 else 'landscape'
        sizes = '(max-width: 850px) calc(100vw - 54px), '
        sizes += '520px' if shape == 'portrait' else '(max-width: 1280px) calc(100vw - 330px), 880px'
        return (f'<figure class="manual-screenshot" data-capture="{shape}">'
                f'<a href="{variants[-1][1]}" target="_blank" rel="noopener">'
                f'<img src="{variants[-1][1]}" srcset="{options}" sizes="{sizes}" '
                f'width="{width}" height="{height}"')

    screenshot = r'<figure class="manual-screenshot"><a href="(https://www\.inframan\.cloud/shots/docs/([^"]+))"><img src="\1"'
    return re.sub(screenshot, attrs, body)


CODE_LABELS = {
    'bash': 'Bash', 'dockerfile': 'Dockerfile', 'go': 'Go', 'js': 'JavaScript',
    'json': 'JSON', 'markdown': 'Markdown', 'mermaid': 'Mermaid',
    'powershell': 'PowerShell', 'text': 'Text', 'yaml': 'YAML',
}
CODE_FORMATTER = HtmlFormatter(nowrap=True)


def render_code_blocks(body):
    def render(match):
        language, original = match.groups()
        language_class = f' class="language-{language}"' if language else ''
        text = unescape(re.sub(r'</?span>', '', original))
        try:
            lexer = get_lexer_by_name(language or 'text', stripnl=False, ensurenl=False)
            code = highlight(text, lexer, CODE_FORMATTER)
            if not text.endswith('\n'):
                code = code.removesuffix('\n')
        except ClassNotFound:
            code = original
        label = esc(CODE_LABELS.get(language, language) if language else 'Text')
        return (
            '<div class="manual-code">'
            f'<div class="manual-code-toolbar"><span>{label}</span>'
            '<span class="manual-code-status" role="status"></span>'
            '<button type="button" data-copy-code aria-label="Copy code" hidden>Copy</button></div>'
            f'<pre tabindex="0" aria-label="{label} code"><code{language_class}>{code}</code></pre>'
            '</div>'
        )

    return re.sub(r'<pre><code(?: class="language-([\w-]+)")?>(.*?)</code></pre>', render, body, flags=re.S)


def chapter_links(groups):
    chapters = []
    for group, (title, description, entries) in groups.items():
        links = ''.join(
            f'<li><a href="{route(entry["slug"])}">{esc(entry["title"])}</a></li>'
            for entry in entries
        )
        chapters.append(
            f'<section class="manual-group" id="{group}"><h2>{esc(title)}</h2>'
            f'<p>{esc(description)}</p><ul>{links}</ul></section>'
        )
    return '<div class="manual-groups">' + ''.join(chapters) + '</div>'


def pager(order, current):
    if current not in order:
        return ''
    position = order.index(current)
    links = []
    for label, index in [('Previous chapter', position - 1), ('Next chapter', position + 1)]:
        if 0 <= index < len(order):
            entry = order[index]
            links.append(f'<a href="{route(entry["slug"])}"><span>{label}</span>{esc(entry["title"])}</a>')
    return '<nav class="manual-pager" aria-label="Chapter navigation">' + ''.join(links) + '</nav>'


def api_operations(catalog):
    rows = []
    for operation in catalog['capabilities']:
        parameters = []
        for parameter in operation['params']:
            required = 'required' if parameter['required'] else 'optional'
            choices = ', '.join(str(choice) for choice in parameter['enum'])
            constraints = f'; values: {esc(choices)}' if choices else ''
            parameters.append(
                f'<li><code>{esc(parameter["name"])}</code> ({esc(parameter["type"])}, '
                f'{esc(parameter["in"])}, {required}{constraints})</li>'
            )
        inputs = '<ul>' + ''.join(parameters) + '</ul>' if parameters else 'None'
        surfaces = ', '.join(operation['surfaces'])
        mode = 'Write' if operation['mutating'] else 'Read'
        endpoint = catalog['base_path'] + operation['path']
        rows.append(
            f'<tr><th scope="row"><code>{esc(operation["name"])}</code></th>'
            f'<td><code>{esc(operation["method"])} {esc(endpoint)}</code></td>'
            f'<td>{mode}<br><code>{esc(operation["permission"] or "No permission listed")}</code></td>'
            f'<td>{esc(operation["summary"])}<p>Surfaces: {esc(surfaces)}</p>{inputs}</td></tr>'
        )
    count = len(rows)
    return (
        f'<p>{count} operations in catalog version {esc(str(catalog["spec_version"]))}. '
        f'Snapshot retrieved on <time datetime="{esc(catalog["retrieved_on"])}">{esc(catalog["retrieved_on"])}</time>.</p>'
        '<div class="manual-table" tabindex="0" role="region" aria-label="API operations and parameters">'
        '<table class="manual-api-table"><thead><tr><th scope="col">Operation</th><th scope="col">Method and path</th>'
        '<th scope="col">Permission</th><th scope="col">Purpose and parameters</th></tr></thead>'
        '<tbody>' + ''.join(rows) + '</tbody></table></div>'
    )


def docs_markdown(origin, path, title, description, body):
    converter = HTML2Text(baseurl=origin + path, bodywidth=0)
    converter.unicode_snob = True
    converter.skip_internal_links = False
    markdown = '\n'.join(line.rstrip() for line in converter.handle(body).expandtabs(4).strip().splitlines())
    return f'# {title}\n\n{description}\n\n[Read on the web]({origin}{path})\n\n{markdown}\n'


def render_manual(root, origin, head, footer, write):
    directory = root / 'content/docs'
    reference = directory / 'reference'
    public = root / 'dist'
    entries = json.loads((reference / 'index.json').read_text())
    stories = json.loads((directory / 'figures.json').read_text())
    screenshots = json.loads((directory / 'media.json').read_text())
    catalog = json.loads((directory / 'api-capabilities.json').read_text())
    walkthrough = {'slug': 'deployment-walkthrough', 'title': 'Deployment walkthrough', 'short': 'Interactive walkthrough'}
    groups = assemble_groups(entries + [walkthrough])
    order = [entry for _, _, members in groups.values() for entry in members]
    assets = '<link rel="stylesheet" href="/manual.css"><link rel="stylesheet" href="/manual-syntax.css"><script src="/manual.js" defer></script>'
    guide_path = '/docs/deployment-walkthrough/'
    guide_head = head(guide_path, 'Deployment Walkthrough | Inframan Docs',
                      'Follow a change from GitHub into Kubernetes and experiment with traffic, release health and rollback.',
                      [('/docs/', 'Docs'), (guide_path, 'Deployment walkthrough')])
    guide_assets = (
        '<link rel="stylesheet" href="/visual-docs.css"><script src="/visual-docs.js" defer></script>'
        f'<link rel="alternate" type="text/markdown" href="{guide_path}index.md">'
    )
    guide_html = (root / 'content/visual-docs.html').read_text()
    write(guide_path, guide_head.replace('</head>', guide_assets + '</head>')
          + guide_html + footer() + '</body></html>')

    search_index = []
    documents = []
    for entry in entries:
        slug = entry['slug']
        path = route(slug)
        home = slug == 'index'
        group = topic_group(slug)
        title = 'Inframan documentation' if home else entry['title']
        previous_walkthrough = (
            '<p class="manual-special"><a href="/docs/deployment-walkthrough/">Try the interactive deployment walkthrough</a></p>'
            if slug in ('index', 'get-started/how-it-works', 'deploy/revisions') else ''
        )
        primary = screenshot_media((reference / (slug + '.html')).read_text(), screenshots)
        primary = primary.replace('href="/docs/index/"', 'href="/docs/"')
        if slug == 'api':
            primary = primary.replace('<!-- API_OPERATIONS -->', api_operations(catalog))
        sections = headings(primary)
        visual = diagram(slug, stories[slug]) if slug in stories else ''
        if slug == 'get-started/concepts':
            visual = (root / 'content/concept-map.html').read_text() + (
                '<details class="concept-tour"><summary>Explore the interactive walkthrough</summary>'
                + visual + '</details>')
            primary = primary.replace('<div class="manual-component">', '<div class="manual-component" id="definitions">', 1)
            sections[:0] = ['<li><a href="#concept-map">Concept map</a></li>', '<li><a href="#definitions">Definitions</a></li>']
        toc = '<nav class="manual-toc" aria-label="On this page"><p>On this page</p><ul>' + ''.join(sections) + '</ul></nav>' if sections and not home else ''
        if home:
            title_html = '<h1>Inframan <em>documentation.</em></h1>'
            header_links = ('<div class="manual-actions"><a class="btn primary" href="/docs/quickstart/">Start the quickstart</a>'
                            '<a href="/docs/get-started/how-it-works/">How Inframan works</a>'
                            '<a href="/trust/">Cloud access and security review</a></div>')
        else:
            title_html = f'<h1>{esc(title)}</h1>'
            header_links = ''
        layout = (
            '<main id="main" class="manual-layout">' + sidebar(groups, slug) + '<article class="manual-article">'
            + f'<header class="manual-header"><p class="manual-kicker">{esc("Inframan Docs" if home else GROUPS[group][0])}</p>'
            + title_html + f'<p class="manual-dek">{esc(entry["description"])}</p>' + header_links + '</header>'
            + toc + visual
            + previous_walkthrough + (chapter_links(groups) if home else '')
            + '<div class="manual-reference">' + render_code_blocks(primary) + '</div>'
            + pager(order, entry) + '</article>' + toc + '</main>'
        )
        crumbs = [(path, 'Docs')] if home else [('/docs/', 'Docs'), (path, title)]
        page_head = head(path, title + ' | Inframan Docs' if not home else 'Inframan Documentation | Cloud, Kubernetes and Deployment',
                         entry['description'], crumbs)
        markdown_path = path + 'index.md'
        markdown_asset = f'<link rel="alternate" type="text/markdown" href="{markdown_path}">'
        write(path, page_head.replace('</head>', assets + markdown_asset + '</head>') + layout + footer() + '</body></html>')
        markdown = docs_markdown(origin, path, title, entry['description'], (chapter_links(groups) if home else '') + primary)
        (public / markdown_path.lstrip('/')).write_text(markdown, encoding='utf-8')
        documents.append(markdown)
        search_index.append({
            'title': title,
            'path': path,
            'description': entry['description'],
            'group': GROUPS[group][0],
            'sections': all_headings(primary),
            'body': clean_body_text(primary.split('<table class="manual-api-table">', 1)[0]) if slug == 'api' else clean_body_text(primary),
        })
    walkthrough_keywords = (
        'deployment walkthrough github push revision canary traffic split rollback '
        'readiness health check buildkit buildpacks eks gke kubernetes registry '
        'istio prometheus loki tempo alert cloud boundary'
    )
    search_index.append({
        'title': 'Deployment walkthrough',
        'path': guide_path,
        'description': 'Interactive release health and traffic examples.',
        'group': 'Deploy',
        'sections': all_headings(guide_html),
        'body': clean_body_text(guide_html) + ' ' + walkthrough_keywords,
    })
    guide_markdown = docs_markdown(origin, guide_path, walkthrough['title'], 'Interactive release health and traffic examples.', guide_html)
    (public / 'docs/deployment-walkthrough/index.md').write_text(guide_markdown, encoding='utf-8')
    documents.append(guide_markdown)
    (public / 'docs/search-index.json').write_text(json.dumps(search_index, ensure_ascii=False, separators=(',', ':')) + '\n')
    (public / 'llms-full.txt').write_text(
        f'# Inframan documentation\n\n> Full documentation export. For the resource index, see {origin}/llms.txt.\n\n'
        + '\n\n---\n\n'.join(document.rstrip() for document in documents) + '\n',
        encoding='utf-8',
    )
    return [route(entry['slug']) for entry in entries] + [guide_path]
