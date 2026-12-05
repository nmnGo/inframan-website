(() => {
  const inputs = document.getElementById('pricing-inputs');
  if (!inputs) return;

  const total = document.getElementById('pricing-total');
  const help = document.getElementById('pricing-help');
  const cloudNote = help.textContent;
  const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
  const controls = Array.from(inputs.querySelectorAll('.pricing-control'), (control) => {
    const number = control.querySelector('input[type="number"]');
    const slider = control.querySelector('input[type="range"]');
    return { number, slider, startingMax: Number(slider.max), rate: Number(number.dataset.monthlyRate) };
  });

  const valid = (number) => number.validity.valid && Number.isFinite(number.valueAsNumber);

  function showEstimate() {
    const ready = controls.every(({ number }) => valid(number));
    const cost = ready ? controls.reduce((sum, { number, rate }) => sum + number.valueAsNumber * rate, 0) : 0;
    total.value = ready ? currency.format(cost) : '—';
    help.textContent = ready ? cloudNote : 'Enter a number from 0 to 1,000,000 in each field.';
  }

  for (const { number, slider, startingMax } of controls) {
    number.addEventListener('input', () => {
      if (valid(number)) {
        slider.max = Math.max(startingMax, number.valueAsNumber);
        slider.value = number.value;
      }
      showEstimate();
    });
    slider.addEventListener('input', () => {
      number.value = slider.value;
      showEstimate();
    });
  }
  inputs.disabled = false;
  showEstimate();
})();
