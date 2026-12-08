(() => {
  const inputs = document.getElementById('pricing-inputs');
  if (!inputs) return;

  const total = document.getElementById('pricing-total');
  const help = document.getElementById('pricing-help');
  const hours = document.getElementById('pricing-hours');
  const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
  const controls = Array.from(inputs.querySelectorAll('.pricing-control'), (control) => {
    const number = control.querySelector('input[type="number"]');
    const slider = control.querySelector('input[type="range"]');
    return {
      key: number?.id?.replace(/^pricing-/, '') || '',
      number,
      slider,
      startingMax: Number(slider?.max || 0),
      rate: Number(number?.dataset.monthlyRate || 0)
    };
  }).filter(({ number, slider }) => Boolean(number && slider));

  const presets = Array.from(document.querySelectorAll('.pricing-preset'));
  const vcpu = controls.find(({ key }) => key === 'vcpu');
  const ram = controls.find(({ key }) => key === 'ram');
  const valid = (input) => input.validity.valid && Number.isFinite(input.valueAsNumber);

  function syncPresetState() {
    for (const button of presets) {
      const matches = hours.valueAsNumber === 24
        && vcpu.number.valueAsNumber === Number(button.dataset.vcpu)
        && ram.number.valueAsNumber === Number(button.dataset.ram);
      button.setAttribute('aria-pressed', String(matches));
    }
  }

  function showEstimate() {
    const errors = [];
    if (!controls.every(({ number }) => valid(number))) {
      errors.push('Enter vCPU and RAM values from 0 to 1,000,000.');
    }
    if (!valid(hours)) errors.push('Enter daily runtime from 0 to 24 hours.');
    help.textContent = errors.join(' ');
    if (errors.length) {
      total.value = '—';
    } else {
      const fullMonthFee = controls.reduce((sum, { number, rate }) => sum + number.valueAsNumber * rate, 0);
      total.value = currency.format(fullMonthFee * (hours.valueAsNumber / 24));
    }
    syncPresetState();
  }

  function setControlValue(control, value) {
    if (!control || !Number.isFinite(value) || value < 0) return;
    control.number.value = String(value);
    control.slider.max = String(Math.max(control.startingMax, value));
    control.slider.value = String(value);
  }

  for (const control of controls) {
    const { number, slider, startingMax } = control;
    number.addEventListener('input', () => {
      if (valid(number)) {
        slider.max = String(Math.max(startingMax, number.valueAsNumber));
        slider.value = number.value;
      }
      showEstimate();
    });
    slider.addEventListener('input', () => {
      number.value = slider.value;
      showEstimate();
    });
  }

  for (const button of presets) {
    button.addEventListener('click', () => {
      setControlValue(vcpu, Number(button.dataset.vcpu));
      setControlValue(ram, Number(button.dataset.ram));
      hours.value = '24';
      showEstimate();
    });
  }

  hours.addEventListener('input', showEstimate);
  inputs.disabled = false;
  showEstimate();
})();
