(() => {
  const tools = document.getElementById('journal-tools');
  const search = document.getElementById('blog-search');
  const topic = document.getElementById('blog-topic');
  if (!tools || !search || !topic) return;
  const cards = Array.from(document.querySelectorAll('[data-article]'));
  const status = document.getElementById('blog-result-count');
  const empty = document.getElementById('blog-empty');
  const more = document.getElementById('blog-more');
  const pageSize = 12;
  let limit = pageSize;
  const featured = document.getElementById('blog-feature-section');
  const params = new URLSearchParams(location.search);
  const normalize = value => value.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  const searchable = cards.map(card => normalize(card.textContent + ' ' + card.dataset.search));
  const savedTopic = params.get('topic');
  const legacyTopics = JSON.parse(topic.dataset.legacyTopics);
  const queryTopic = Object.hasOwn(legacyTopics, savedTopic) ? legacyTopics[savedTopic] : savedTopic;
  if (Array.from(topic.options).some(option => option.value === queryTopic)) topic.value = queryTopic;
  search.value = params.get('q') || '';
  function update() {
    const words = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    const filtering = Boolean(words.length || topic.value !== 'All');
    let count = 0;
    cards.forEach((card, index) => {
      const match = (topic.value === 'All' || card.dataset.category === topic.value)
        && (filtering || !card.hasAttribute('data-featured-card'))
        && words.every(word => searchable[index].includes(word));
      if (match) count++;
      card.hidden = !match || count > limit;
    });
    featured.hidden = filtering;
    status.textContent = filtering ? count + (count === 1 ? ' article' : ' articles') : '';
    empty.hidden = count !== 0;
    more.hidden = count <= limit;
    const url = new URL(location.href);
    if (search.value.trim()) url.searchParams.set('q', search.value.trim());
    else url.searchParams.delete('q');
    if (topic.value !== 'All') url.searchParams.set('topic', topic.value);
    else url.searchParams.delete('topic');
    if (url.href !== location.href) history.replaceState(null, '', url.href);
  }
  tools.hidden = false;
  function resetLimit() {
    limit = pageSize;
    update();
  }
  search.addEventListener('input', resetLimit);
  topic.addEventListener('change', resetLimit);
  more.addEventListener('click', () => {
    const previousVisible = cards.filter(card => !card.hidden).length;
    limit += pageSize;
    update();
    cards.filter(card => !card.hidden)[previousVisible]?.querySelector('a')?.focus();
  });
  document.getElementById('blog-reset').addEventListener('click', () => {
    search.value = '';
    topic.value = 'All';
    resetLimit();
    search.focus();
  });
  update();
})();
