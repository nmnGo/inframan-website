(() => {
  'use strict';
  // Keep previously shared homepage booking links useful after moving the calendar.
  if ((location.pathname === '/' || location.pathname === '/index.html') && location.hash === '#contact') {
    location.replace('/book-a-demo/');
    return;
  }
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.navlinks');
  if (menu && nav) {
    function closeMenu() { menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Open navigation');nav.classList.remove('open'); }
    menu.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') !== 'true'; menu.setAttribute('aria-expanded', String(open)); menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation'); nav.classList.toggle('open',open); });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click',closeMenu));
    document.addEventListener('keydown', event => { if(event.key === 'Escape' && nav.classList.contains('open')) {closeMenu();menu.focus();} });
  }
  if (document.querySelector('.site-faq-list')) {
    const openLinkedAnswer = () => {
      const question = document.getElementById(location.hash.slice(1));
      if (question?.matches('details.site-faq-item')) question.open = true;
    };
    window.addEventListener('hashchange', openLinkedAnswer);
    openLinkedAnswer();
  }
  const year=document.getElementById('year');if(year)year.textContent=new Date().getFullYear();
})();

// Local coordinates keep the light anchored to the card as the page scrolls.
(() => {
  const cards = document.querySelectorAll('.platform-step,.platform-control,.intent-card,.catalog-card');
  if (!cards.length) return;
  const motion = matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)');
  let frame, latest;
  function paint() {
    frame = 0;
    const {card, x, y} = latest;
    const bounds = card.getBoundingClientRect();
    card.style.setProperty('--px', (x - bounds.left) + 'px');
    card.style.setProperty('--py', (y - bounds.top) + 'px');
  }
  function track(event) {
    if (event.pointerType === 'touch') return;
    latest = {card: event.currentTarget, x: event.clientX, y: event.clientY};
    if (!frame) frame = requestAnimationFrame(paint);
  }
  function sync() {
    for (const card of cards) {
      if (motion.matches) card.addEventListener('pointermove', track);
      else card.removeEventListener('pointermove', track);
    }
  }
  motion.addEventListener('change', sync);
  sync();
})();
