(() => {
  const group = document.querySelector('.footer-assistants');
  if (!group) return;

  const copyButton = group.querySelector('[data-copy-prompt]');
  const copyLabel = copyButton.querySelector('[data-copy-label]');
  const prompt = group.querySelector('#assistant-prompt');
  const fallback = group.querySelector('.assistant-fallback');
  let resetLabel;

  copyButton.addEventListener('click', async () => {
    clearTimeout(resetLabel);
    try {
      await navigator.clipboard.writeText(prompt.value);
      fallback.hidden = true;
      copyLabel.textContent = 'Copied';
      resetLabel = setTimeout(() => { copyLabel.textContent = 'Copy prompt'; }, 2000);
    } catch {
      copyLabel.textContent = 'Copy prompt';
      fallback.hidden = false;
      prompt.focus();
      prompt.select();
    }
  });
})();
