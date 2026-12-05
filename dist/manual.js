(() => {
  const walkthroughSections = new Set(['#cloud-boundary', '#push-to-revision', '#traffic-routing', '#failed-release']);
  if (window.location.pathname === '/docs/' && walkthroughSections.has(window.location.hash)) {
    window.location.replace('/docs/deployment-walkthrough/' + window.location.hash);
    return;
  }

  const drawer = document.querySelector('.manual-navigation');
  const compact = window.matchMedia('(max-width: 850px)');
  if (drawer) {
    const setDrawer = event => { drawer.open = !event.matches; };
    setDrawer(compact);
    compact.addEventListener('change', setDrawer);
  }

  document.querySelectorAll('[data-sketch]').forEach(figure => {
    const controls = figure.querySelector('.sketch-controls');
    const buttons = [...controls.querySelectorAll('[data-sketch-view]')];
    const panels = [...figure.querySelectorAll('[data-sketch-panel]')];
    controls.addEventListener('click', event => {
      const button = event.target.closest('[data-sketch-view]');
      if (!button) return;
      buttons.forEach(option => option.setAttribute('aria-pressed', String(option === button)));
      panels.forEach(panel => { panel.hidden = panel.dataset.sketchPanel !== button.dataset.sketchView; });
    });
    controls.hidden = false;
  });

  const search = document.querySelector('[data-manual-search]');
  if (!search) return;
  const input = search.querySelector('input');
  const list = search.querySelector('ul');
  const status = search.querySelector('[role=status]');
  let indexRequest;
  let revision = 0;

  function fetchIndex() {
    indexRequest ??= fetch('/docs/search-index.json').then(response => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    }).catch(error => {
      indexRequest = undefined;
      throw error;
    });
    return indexRequest;
  }

  function renderResult(page) {
    const item = document.createElement('li');
    const link = document.createElement('a');
    const group = document.createElement('span');
    link.href = page.path;
    link.textContent = page.title;
    group.textContent = page.group;
    link.append(group);
    item.append(link);
    return item;
  }

  input.addEventListener('input', async () => {
    const current = ++revision;
    const query = input.value.trim().toLowerCase();
    list.replaceChildren();
    list.hidden = true;
    status.textContent = '';
    if (!query) return;
    try {
      const index = await fetchIndex();
      if (current !== revision) return;
      const terms = query.split(/\s+/);
      const matches = index.map(page => {
        const title = page.title.toLowerCase();
        const summary = [page.description, page.group, ...page.sections].join(' ').toLowerCase();
        const score = title.includes(query) ? 6 : 0;
        const ranked = terms.map(term => title.includes(term) ? 4 : summary.includes(term) ? 1 : 0);
        return {page, score: ranked.every(Boolean) ? score + ranked.reduce((a, b) => a + b, 0) : 0};
      }).filter(item => item.score).sort((a, b) => b.score - a.score || a.page.title.localeCompare(b.page.title));
      list.replaceChildren(...matches.slice(0, 8).map(match => renderResult(match.page)));
      list.hidden = !matches.length;
      status.textContent = matches.length ? `${matches.length} result${matches.length === 1 ? '' : 's'}` : 'No matching chapters.';
    } catch {
      if (current === revision) status.textContent = 'Search is unavailable. Browse the chapters below.';
    }
  });
  search.hidden = false;
})();
