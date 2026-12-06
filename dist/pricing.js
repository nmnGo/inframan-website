(() => {
  const inputs = document.getElementById('pricing-inputs');
  if (!inputs) return;

  const total = document.getElementById('pricing-total');
  const help = document.getElementById('pricing-help');
  const cloudNote = help ? help.textContent : '';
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
  const valid = (number) => number.validity.valid && Number.isFinite(number.valueAsNumber);

  function syncPresetState() {
    if (!presets.length) return;
    const vcpuCtrl = controls.find(({ key }) => key === 'vcpu') || controls[0];
    const ramCtrl = controls.find(({ key }) => key === 'ram') || controls[1];
    const currentVcpu = vcpuCtrl && valid(vcpuCtrl.number) ? vcpuCtrl.number.valueAsNumber : null;
    const currentRam = ramCtrl && valid(ramCtrl.number) ? ramCtrl.number.valueAsNumber : null;
    for (const button of presets) {
      const targetVcpu = Number(button.dataset.vcpu);
      const targetRam = Number(button.dataset.ram);
      const matches = Number.isFinite(targetVcpu)
        && Number.isFinite(targetRam)
        && currentVcpu === targetVcpu
        && currentRam === targetRam;
      button.setAttribute('aria-pressed', String(matches));
    }
  }

  function showEstimate() {
    const ready = controls.every(({ number }) => valid(number));
    const cost = ready ? controls.reduce((sum, { number, rate }) => sum + number.valueAsNumber * rate, 0) : 0;
    if (total) total.value = ready ? currency.format(cost) : '—';
    if (help) help.textContent = ready ? cloudNote : 'Enter a number from 0 to 1,000,000 in each field.';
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
      const vcpuVal = Number(button.dataset.vcpu);
      const ramVal = Number(button.dataset.ram);
      const vcpuCtrl = controls.find(({ key }) => key === 'vcpu') || controls[0];
      const ramCtrl = controls.find(({ key }) => key === 'ram') || controls[1];
      setControlValue(vcpuCtrl, vcpuVal);
      setControlValue(ramCtrl, ramVal);
      showEstimate();
    });
  }

  inputs.disabled = false;
  showEstimate();
})();
