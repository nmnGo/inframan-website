(() => {
  'use strict';

  /* Band 1 Copyable CLI Pill */
  document.querySelectorAll('[data-copy-cli]').forEach((cli) => {
    const tag = cli.querySelector('.cli-copy-tag');
    let timer;
    cli.addEventListener('click', async () => {
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(cli.dataset.copyCli);
      } catch {
        const area = document.createElement('textarea');
        area.value = cli.dataset.copyCli;
        area.setAttribute('readonly', '');
        area.style.cssText = 'position:fixed;opacity:0';
        document.body.append(area);
        area.select();
        try { document.execCommand('copy'); } catch {}
        area.remove();
      }
      cli.dataset.copied = 'true';
      if (tag) tag.textContent = 'Copied ✓';
      timer = setTimeout(() => {
        cli.dataset.copied = 'false';
        if (tag) tag.textContent = 'Copy';
      }, 2000);
    });
  });

  /* Band 2 Tabbed Product Stage */
  document.querySelectorAll('[data-tabs]').forEach((group) => {
    const tablist = group.querySelector('[role=tablist]');
    if (!tablist) return;
    const tabs = [...tablist.querySelectorAll('[role=tab]')];
    const panel = group.querySelector('[role=tabpanel]');

    function select(index, focus = false) {
      const active = tabs[index];
      tabs.forEach((tab, at) => {
        tab.setAttribute('aria-selected', String(at === index));
        tab.tabIndex = at === index ? 0 : -1;
      });
      if (panel && active) panel.setAttribute('aria-labelledby', active.id);
      if (group.dataset.tabs === 'hero-stage' && panel) {
        panel.querySelectorAll('.hero-stage-pane').forEach((item, at) => { item.hidden = at !== index; });
      }
      if (focus && active) active.focus();
    }

    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => select(index));
      tab.addEventListener('keydown', (event) => {
        let next;
        if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
        if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
        if (event.key === 'Home') next = 0;
        if (event.key === 'End') next = tabs.length - 1;
        if (next === undefined) return;
        event.preventDefault();
        select(next, true);
      });
    });

    group.querySelectorAll('[data-stage-nav]').forEach((btn) => {
      btn.addEventListener('click', () => select(Number(btn.dataset.stageNav), true));
    });
  });

  /* Stateful Mockup Buttons (Band 2, Band 4, Band 5, Band 6) */
  document.querySelectorAll('[data-toggle-state]').forEach((btn) => {
    const original = btn.textContent;
    btn.setAttribute('aria-pressed', 'false');
    btn.addEventListener('click', () => {
      const active = btn.classList.toggle('confirmed');
      btn.setAttribute('aria-pressed', String(active));
      btn.textContent = active ? btn.dataset.toggleState : original;
    });
  });

  /* Band 5 Lifecycle Scroll-Spy */
  const lifecycleLinks = [...document.querySelectorAll('.lifecycle-nav a')];
  if (lifecycleLinks.length && 'IntersectionObserver' in window) {
    const map = new Map(lifecycleLinks.map((a) => [a.getAttribute('href').slice(1), a]));
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        lifecycleLinks.forEach((link) => link.setAttribute('aria-current', 'false'));
        map.get(entry.target.id)?.setAttribute('aria-current', 'true');
      }
    }, { rootMargin: '-35% 0px -50% 0px' });
    document.querySelectorAll('.step-row[id]').forEach((el) => observer.observe(el));
  }

  /* Homepage pricing estimator */
  const miniEst = document.querySelector('[data-mini-estimator]');
  if (miniEst) {
    const vcpu = document.getElementById('est-vcpu');
    const ram = document.getElementById('est-ram');
    const hours = document.getElementById('est-hours');
    const vcpuVal = document.getElementById('est-vcpu-val');
    const ramVal = document.getElementById('est-ram-val');
    const hoursVal = document.getElementById('est-hours-val');
    const totalOut = document.getElementById('est-total');
    const vcpuRate = Number(miniEst.dataset.vcpuRate);
    const ramRate = Number(miniEst.dataset.ramRate);
    const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });

    function updateEstimator() {
      const requestedVcpu = vcpu.valueAsNumber;
      const requestedRam = ram.valueAsNumber;
      const dailyHours = hours.valueAsNumber;
      vcpuVal.textContent = requestedVcpu + ' vCPU';
      ramVal.textContent = requestedRam + ' GB';
      hoursVal.textContent = dailyHours + ' h';
      const fullMonthFee = requestedVcpu * vcpuRate + requestedRam * ramRate;
      totalOut.value = currency.format(fullMonthFee * (dailyHours / 24)) + ' / mo';
    }
    [vcpu, ram, hours].forEach((input) => input?.addEventListener('input', updateEstimator));
    updateEstimator();
  }
})();
