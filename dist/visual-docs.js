(() => {
  const trafficShares = {
    waiting: ['100%', '0%'],
    split: ['90%', '10%'],
    latest: ['0%', '100%'],
    rollback: ['100%', '0%'],
  };

  document.querySelectorAll('[data-doc-demo]').forEach(figure => {
    const controls = figure.querySelector('.docs-controls');
    const buttons = [...controls.querySelectorAll('[data-doc-mode]')];
    const descriptions = [...figure.querySelectorAll('[data-doc-copy]')];
    const currentShare = figure.querySelector('[data-current-share]');
    const newShare = figure.querySelector('[data-new-share]');

    controls.addEventListener('click', event => {
      const button = event.target.closest('[data-doc-mode]');
      if (!button || button.dataset.docMode === figure.dataset.state) return;

      const mode = button.dataset.docMode;
      figure.dataset.state = mode;
      buttons.forEach(option => option.setAttribute('aria-pressed', String(option === button)));
      descriptions.forEach(description => { description.hidden = description.dataset.docCopy !== mode; });
      if (currentShare && newShare) {
        const [current, next] = trafficShares[mode];
        currentShare.textContent = current;
        newShare.textContent = next;
      }
    });

    controls.hidden = false;
  });
})();
