(() => {
  'use strict';
  if ((location.pathname === '/' || location.pathname === '/index.html') && location.hash === '#contact') {
    location.replace('/book-a-demo/');
    return;
  }

  const highlights = document.querySelector('.header-highlights');
  if (highlights) {
    const viewport = highlights.querySelector('.header-highlight-window');
    const messages = [...viewport.children];
    const toggle = highlights.querySelector('.header-highlights-toggle');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let active = 0;
    let timer;
    let paused = false;

    function scheduleNextHighlight() {
      clearTimeout(timer);
      toggle.hidden = motion.matches;
      if (paused || motion.matches || document.hidden || highlights.matches(':hover, :focus-within')) return;
      timer = setTimeout(() => {
        messages[active].hidden = true;
        active = (active + 1) % messages.length;
        messages[active].hidden = false;
        viewport.classList.add('is-rotating');
        scheduleNextHighlight();
      }, 6000);
    }

    toggle.addEventListener('click', () => {
      paused = !paused;
      toggle.setAttribute('aria-label', paused ? 'Play announcements' : 'Pause announcements');
      scheduleNextHighlight();
    });
    highlights.addEventListener('pointerenter', scheduleNextHighlight);
    highlights.addEventListener('pointerleave', scheduleNextHighlight);
    highlights.addEventListener('focusin', scheduleNextHighlight);
    highlights.addEventListener('focusout', (event) => {
      if (!highlights.contains(event.relatedTarget)) requestAnimationFrame(scheduleNextHighlight);
    });
    motion.addEventListener('change', scheduleNextHighlight);
    document.addEventListener('visibilitychange', scheduleNextHighlight);
    scheduleNextHighlight();
  }

  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.navlinks');
  if (menu && nav) {
    function closeMenu() {
      menu.setAttribute('aria-expanded', 'false');
      menu.setAttribute('aria-label', 'Open navigation');
      nav.classList.remove('open');
      const dropTrigger = nav.querySelector('.nav-dropdown-trigger');
      const dropMenu = nav.querySelector('.nav-dropdown-menu');
      if (dropTrigger) dropTrigger.setAttribute('aria-expanded', 'false');
      if (dropMenu) dropMenu.hidden = true;
    }
    menu.addEventListener('click', () => {
      const open = menu.getAttribute('aria-expanded') !== 'true';
      menu.setAttribute('aria-expanded', String(open));
      menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
      nav.classList.toggle('open', open);
      if (open) nav.querySelector('button, a')?.focus();
      else closeMenu();
    });
    nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && nav.classList.contains('open')) {
        if (nav.querySelector('.nav-dropdown-trigger[aria-expanded="true"]')) return;
        closeMenu();
        menu.focus();
      }
    });
    document.addEventListener('click', (event) => {
      if (!nav.classList.contains('open')) return;
      if (nav.contains(event.target) || menu.contains(event.target)) return;
      closeMenu();
    });
    document.addEventListener('focusin', (event) => {
      if (nav.classList.contains('open') && event.target !== menu && !nav.contains(event.target)) closeMenu();
    });
    const desktopMedia = window.matchMedia('(min-width: 961px)');
    const handleViewport = () => {
      if ((desktopMedia.matches || window.innerWidth > 960) && nav.classList.contains('open')) {
        closeMenu();
      }
    };
    desktopMedia.addEventListener?.('change', handleViewport);
    window.addEventListener('resize', handleViewport);
  }

  const drop = document.querySelector('.nav-dropdown');
  if (drop) {
    const trigger = drop.querySelector('.nav-dropdown-trigger');
    const panel = drop.querySelector('.nav-dropdown-menu');
    const wide = matchMedia('(min-width: 961px)');
    let hoverOpened = false;
    const setOpen = (open) => {
      if (!trigger || !panel) return;
      trigger.setAttribute('aria-expanded', String(open));
      panel.hidden = !open;
      if (!open) hoverOpened = false;
    };
    trigger?.addEventListener('click', () => {
      if (hoverOpened && trigger.getAttribute('aria-expanded') === 'true') {
        hoverOpened = false;
        return;
      }
      setOpen(trigger.getAttribute('aria-expanded') !== 'true');
    });
    drop.addEventListener('pointerenter', (e) => {
      if (wide.matches && e.pointerType !== 'touch' && trigger?.getAttribute('aria-expanded') !== 'true') {
        hoverOpened = true;
        setOpen(true);
      }
    });
    drop.addEventListener('pointerleave', (e) => {
      if (wide.matches && e.pointerType !== 'touch' && !panel?.contains(document.activeElement)) setOpen(false);
    });
    drop.addEventListener('focusout', (e) => {
      if (!drop.contains(e.relatedTarget)) setOpen(false);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && trigger?.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        trigger.focus();
      }
    });
    document.addEventListener('click', (e) => {
      if (!drop.contains(e.target)) setOpen(false);
    });
  }

  if (document.querySelector('.site-faq-list')) {
    const openLinkedAnswer = () => {
      const question = document.getElementById(location.hash.slice(1));
      if (question?.matches('details.site-faq-item')) question.open = true;
    };
    window.addEventListener('hashchange', openLinkedAnswer);
    openLinkedAnswer();
  }

  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
