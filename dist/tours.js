(() => {
  'use strict';
  const workflows = {
    deploy: {title:'From a commit to a running service.',lines:['Push to your configured Git branch','Build the application image','Deploy into your cloud account','Follow the release in your console','Inspect logs, metrics, and revisions']},
    observe: {title:'The context behind your application.',lines:['Open the application in your console','Review application metrics','Read the related logs and alerts','Inspect recent deployment changes','Investigate with the full context']},
    recover: {title:'Known failures. Deterministic actions.',lines:['Detect a supported platform failure','Evaluate the configured rule','Apply a fix within defined limits','Reconcile the platform state','Escalate unfamiliar failure cases']}
  };
  function setupTabs(tabs, select, tourName, {intervalMs = 7000, onPlaybackChange} = {}) {
    if (!tabs.length) return;
    const tablist = tabs[0].parentElement;
    const region = tablist.closest('.pipeline-figure, .home-console-grid, .hero-terminal');
    if (!region) return;
    const existingControl = region.querySelector('#pipeline-motion');
    const control = existingControl || document.createElement('button');
    if (!existingControl) {
      control.type = 'button';
      control.className = 'tour-playback';
      tablist.after(control);
    }
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    let playing = !reducedMotion.matches;
    let onScreen = 'IntersectionObserver' in window ? null : true;
    let reading = false;
    let animationRunning;
    let timer;

    function schedule() {
      window.clearTimeout(timer);
      if (onScreen === null) return;
      const visible = playing && onScreen && !document.hidden;
      if (animationRunning !== visible) {
        animationRunning = visible;
        onPlaybackChange?.(visible);
      }
      if (!visible || reading) return;
      timer = window.setTimeout(() => {
        const current = tabs.findIndex(tab => tab.getAttribute('aria-selected') === 'true');
        activate(tabs[(current + 1) % tabs.length]);
      }, intervalMs);
    }
    function syncPlayback() {
      const label = (playing ? 'Pause ' : 'Play ') + tourName;
      control.setAttribute('aria-label', label);
      control.title = label;
      control.hidden = false;
      if (existingControl) control.classList.toggle('is-playing', playing);
      else control.textContent = label;
      schedule();
    }
    control.addEventListener('click', () => {
      playing = !playing;
      syncPlayback();
    });
    reducedMotion.addEventListener('change', event => {
      playing = !event.matches;
      syncPlayback();
    });
    function setReading(target) {
      reading = !!target && region.contains(target) && target !== control;
      schedule();
    }
    region.addEventListener('focusin', event => setReading(event.target));
    region.addEventListener('focusout', event => setReading(event.relatedTarget));
    document.addEventListener('visibilitychange', schedule);
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        onScreen = entries[entries.length - 1].isIntersecting;
        schedule();
      });
      observer.observe(region);
    }
    syncPlayback();
    function activate(tab) {
      tabs.forEach(item => {
        const selected = item === tab;
        item.setAttribute('aria-selected', String(selected));
        item.tabIndex = selected ? 0 : -1;
      });
      select(tab);
      schedule();
    }

    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => activate(tab));
      tab.addEventListener('keydown', event => {
        const vertical = tab.parentElement.getAttribute('aria-orientation') === 'vertical';
        const previousKey = vertical ? 'ArrowUp' : 'ArrowLeft';
        const nextKey = vertical ? 'ArrowDown' : 'ArrowRight';
        let next;
        if (event.key === previousKey) next = (index + tabs.length - 1) % tabs.length;
        if (event.key === nextKey) next = (index + 1) % tabs.length;
        if (event.key === 'Home') next = 0;
        if (event.key === 'End') next = tabs.length - 1;
        if (next === undefined) return;

        event.preventDefault();
        activate(tabs[next]);
        tabs[next].focus();
      });
    });
  }
  setupTabs([...document.querySelectorAll('[data-workflow]')], tab => {
    const flow = workflows[tab.dataset.workflow];
    document.getElementById('terminal-heading').textContent = flow.title;
    document.getElementById('workflow-panel').setAttribute('aria-labelledby',tab.id);
    const list = document.getElementById('terminal-lines');list.replaceChildren();
    flow.lines.forEach((line,index) => { const item=document.createElement('li');const number=document.createElement('span');number.textContent=String(index+1).padStart(2,'0');item.append(number,document.createTextNode(' '+line));list.append(item); });
  }, 'workflow tour');
  const screens = {
    infrastructure: {
      path: '/assets/console/infra-overview.webp',
      alt: 'Inframan infrastructure overview with cluster, VPC, registry and current alerts',
      caption: 'Infrastructure overview'
    },
    apps: {
      path: '/assets/console/infra-apps.webp',
      alt: 'Installed CI/CD, gateway, monitoring and open-source apps in the Inframan console',
      caption: 'Platform apps'
    },
    incidents: {
      path: '/assets/console/incidents.webp',
      alt: 'Inframan incidents and actions with resource charts and recorded platform actions',
      caption: 'Incidents and actions'
    }
  };
  setupTabs([...document.querySelectorAll('[data-screen]')], tab => {
    const screen = screens[tab.dataset.screen];
    const img = document.getElementById('product-image');
    img.src = screen.path;
    img.alt = screen.alt;
    document.getElementById('product-full-image').href = img.src;
    document.getElementById('product-caption').textContent = screen.caption;
    document.getElementById('product-panel').setAttribute('aria-labelledby', tab.id);
  }, 'console tour', {intervalMs: 6500});
})();
