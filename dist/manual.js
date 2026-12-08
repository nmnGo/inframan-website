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

  if (navigator.clipboard) {
    document.querySelectorAll('[data-copy-code]').forEach(button => {
      const block = button.closest('.manual-code');
      const code = block.querySelector('code');
      const status = block.querySelector('[role=status]');
      let reset;
      button.hidden = false;
      button.addEventListener('click', async () => {
        clearTimeout(reset);
        status.textContent = '';
        try {
          await navigator.clipboard.writeText(code.textContent);
          button.textContent = 'Copied';
          status.textContent = 'Code copied.';
        } catch {
          button.textContent = 'Copy';
          status.textContent = 'Copy failed. Select the code to copy it.';
        }
        reset = setTimeout(() => {
          button.textContent = 'Copy';
          status.textContent = '';
        }, 4000);
      });
    });
  }

  const toc = document.querySelector('.manual-toc');
  if (toc) {
    const narrow = matchMedia('(max-width: 1149px)');
    const placeToc = () => {
      if (narrow.matches) document.querySelector('.manual-header').after(toc);
      else document.querySelector('.manual-layout').append(toc);
    };
    placeToc();
    narrow.addEventListener('change', placeToc);
    const links = [...toc.querySelectorAll('a')];
    const targets = links.map(link => document.getElementById(decodeURIComponent(link.hash.slice(1))));
    let active;
    const highlight = () => {
      const current = links[targets.findLastIndex(el => el && el.getBoundingClientRect().top <= 125)] || links[0];
      if (current === active) return;
      active?.removeAttribute('aria-current');
      active = current;
      active?.setAttribute('aria-current', 'location');
    };
    highlight();
    window.addEventListener('scroll', highlight, {passive: true});
  }

  const search = document.querySelector('[data-manual-search]');
  if (!search) return;
  const input = search.querySelector('input');
  const list = search.querySelector('ul');
  const status = search.querySelector('[role=status]');
  let indexRequest;
  let revision = 0;

  function preparePage(page) {
    const title = (page.title || '').toLowerCase();
    const sections = (page.sections || []).join(' ').toLowerCase();
    const description = (page.description || '').toLowerCase();
    const group = (page.group || '').toLowerCase();
    const body = (page.body || '').toLowerCase();
    return {page, title, sections, description, group, body, combined: `${sections} ${description} ${body}`};
  }

  function fetchIndex() {
    indexRequest ??= fetch('/docs/search-index.json').then(response => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    }).then(pages => pages.map(preparePage)).catch(error => {
      indexRequest = undefined;
      throw error;
    });
    return indexRequest;
  }

  function countHits(text, term) {
    let count = 0;
    let position = 0;
    while (count < 4 && (position = text.indexOf(term, position)) !== -1) {
      count += 1;
      position += term.length;
    }
    return count;
  }

  function scorePage(entry, query, terms) {
    const {title, sections, description, group, body, combined} = entry;
    let score = (title.includes(query) ? 12 : 0)
      + (sections.includes(query) ? 6 : 0) + (description.includes(query) ? 3 : 0);
    for (const term of terms) {
      const points = (title.includes(term) ? 8 : 0) + (sections.includes(term) ? 5 : 0)
        + (description.includes(term) ? 3 : 0) + (group.includes(term) ? 2 : 0)
        + (body.includes(term) ? 1 : 0);
      if (!points) return 0;
      score += points + countHits(combined, term);
    }
    return score;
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
      const matches = index.map(entry => ({page: entry.page, score: scorePage(entry, query, terms)}))
        .filter(item => item.score).sort((a, b) => b.score - a.score || a.page.title.localeCompare(b.page.title));
      list.replaceChildren(...matches.slice(0, 8).map(match => renderResult(match.page)));
      list.hidden = !matches.length;
      status.textContent = matches.length ? `${matches.length} result${matches.length === 1 ? '' : 's'}` : 'No matching chapters.';
    } catch {
      if (current === revision) status.textContent = 'Search is unavailable. Browse the chapters below.';
    }
  });
  search.addEventListener('keydown', event => {
    if (event.key === 'ArrowDown' && event.target === input && !list.hidden) {
      event.preventDefault();
      list.querySelector('a')?.focus();
    } else if (event.key === 'Escape' && list.contains(event.target)) {
      event.preventDefault();
      input.focus();
    }
  });
  search.hidden = false;
  if (/Mac/.test(navigator.platform)) search.querySelector('kbd').textContent = '⌘ K';
  document.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      drawer.open = true;
      input.focus();
      input.select();
    }
  });
})();
