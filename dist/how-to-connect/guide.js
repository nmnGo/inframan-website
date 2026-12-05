(() => {
  const media = window.matchMedia('(prefers-reduced-motion: reduce)');
  const images = [...document.querySelectorAll('.walkthrough')];
  const toggle = document.getElementById('motion-toggle');
  const visibleImages = new Set();
  let paused = media.matches;
  function updateImage(img) {
    const moving = !paused && !document.hidden && visibleImages.has(img);
    const next = moving ? img.dataset.gif : img.dataset.poster;
    if (img.getAttribute('src') !== next) img.src = next;
  }
  function updateMotion() {
    toggle.setAttribute('aria-pressed', String(paused));
    toggle.innerHTML = paused ? 'Play GIFs <span aria-hidden="true">▷</span>' : 'Pause GIFs <span aria-hidden="true">Ⅱ</span>';
    images.forEach(updateImage);
  }
  if ('IntersectionObserver' in window) {
    const motionObserver = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) visibleImages.add(entry.target);
        else visibleImages.delete(entry.target);
        updateImage(entry.target);
      }
    }, { rootMargin: '40px 0px' });
    images.forEach(img => motionObserver.observe(img));
  } else {
    images.forEach(img => visibleImages.add(img));
  }
  toggle.hidden = false;
  toggle.addEventListener('click', () => { paused = !paused; updateMotion(); });
  media.addEventListener('change', event => { paused = event.matches; updateMotion(); });
  document.addEventListener('visibilitychange', () => images.forEach(updateImage));
  updateMotion();
  const links = [...document.querySelectorAll('[data-step]')];
  function mark(id) { links.forEach(a => { if (a.dataset.step === id) a.setAttribute('aria-current','step'); else a.removeAttribute('aria-current'); }); }
  mark(location.hash.slice(1) || 'connect-cloud');
  links.forEach(a => a.addEventListener('click', () => mark(a.dataset.step)));
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => { entries.filter(e => e.isIntersecting).forEach(e => mark(e.target.id)); }, {rootMargin:'-15% 0px -65% 0px',threshold:0});
    document.querySelectorAll('.step').forEach(s => observer.observe(s));
  }
})();
