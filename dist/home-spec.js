(() => {
  'use strict';

  /* Follow the visible release step as the reader scrolls. */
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
