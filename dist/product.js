(() => {
  'use strict';
  const form = document.querySelector('[data-feature-filters]');
  const groups = [...document.querySelectorAll('[data-feature-group]')];
  const count = document.getElementById('feature-results');
  const empty = document.getElementById('feature-empty');

  function applyFilters() {
    const { group, cloud, status } = form.elements;
    let matches = 0;
    groups.forEach(section => {
      let visibleCards = 0;
      section.querySelectorAll('[data-feature]').forEach(card => {
        const matchesGroup = !group.value || section.dataset.featureGroup === group.value;
        const matchesCloud = !cloud.value || card.dataset.cloud.split(' ').includes(cloud.value);
        const matchesStatus = !status.value || card.dataset.status === status.value;
        card.hidden = !(matchesGroup && matchesCloud && matchesStatus);
        visibleCards += Number(!card.hidden);
      });
      section.hidden = visibleCards === 0;
      matches += visibleCards;
    });
    count.textContent = matches + (matches === 1 ? ' feature' : ' features');
    empty.hidden = matches !== 0;
  }

  form.addEventListener('change', applyFilters);
  form.addEventListener('reset', () => requestAnimationFrame(applyFilters));
  const category = new URLSearchParams(location.search).get('pillar');
  if (groups.some(section => section.dataset.featureGroup === category)) {
    form.elements.group.value = category;
  }
  applyFilters();
  document.getElementById('feature-catalogue').hidden = false;
})();
