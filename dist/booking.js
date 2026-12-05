(() => {
  'use strict';
  const host = 'naman@inframan.cloud';
  const byId = id => document.getElementById(id);
  const calendarZone = 'Asia/Kolkata';
  const dateKeyFormatter = timeZone => new Intl.DateTimeFormat('en-GB', {
    timeZone, year: 'numeric', month: '2-digit', day: '2-digit'
  });
  const calendarDate = dateKeyFormatter(calendarZone);
  function dateKey(date, formatter = calendarDate) {
    const parts = Object.fromEntries(formatter.formatToParts(date).map(({ type, value }) => [type, value]));
    return `${parts.year}-${parts.month}-${parts.day}`;
  }
  const today = dateKey(new Date());
  const tomorrow = new Date(today + 'T12:00:00+05:30');
  tomorrow.setUTCDate(tomorrow.getUTCDate() + 1);
  while ([0, 6].includes(tomorrow.getUTCDay())) tomorrow.setUTCDate(tomorrow.getUTCDate() + 1);
  let selectedDay = dateKey(tomorrow);
  let displayMonth = new Date(selectedDay + 'T12:00:00Z');
  displayMonth.setUTCDate(1);
  let selectedStart = null;
  const maxDay = new Date(today + 'T12:00:00Z');
  maxDay.setUTCDate(maxDay.getUTCDate() + 90);
  const lastDay = dateKey(maxDay);
  const monthKey = d => d.toISOString().slice(0, 7);
  const calendarDayLabel = new Intl.DateTimeFormat('en-GB', {
    weekday: 'short', day: 'numeric', month: 'short', timeZone: calendarZone
  });
  function labelDate(key) {
    return calendarDayLabel.format(new Date(key + 'T12:00:00+05:30'));
  }
  function selectButton(group, button) {
    group.querySelector('[aria-pressed="true"]')?.setAttribute('aria-pressed', 'false');
    button.setAttribute('aria-pressed', 'true');
  }
  function renderCalendar() {
    const year = displayMonth.getUTCFullYear(), month = displayMonth.getUTCMonth();
    byId('calendar-month').textContent = new Intl.DateTimeFormat('en-GB', { month: 'long', year: 'numeric', timeZone: 'UTC' }).format(displayMonth);
    const grid = byId('calendar-grid');
    grid.replaceChildren();
    const padding = (displayMonth.getUTCDay() + 6) % 7;
    for (let i = 0; i < padding; i++) grid.append(document.createElement('span'));
    const days = new Date(Date.UTC(year, month + 1, 0)).getUTCDate();
    for (let day = 1; day <= days; day++) {
      const key = `${year}-${String(month + 1).padStart(2, '0')}-${String(day).padStart(2, '0')}`;
      const weekday = new Date(key + 'T12:00:00Z').getUTCDay();
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'calendar-day' + (key === today ? ' today' : '');
      button.textContent = String(day);
      button.disabled = key <= today || key > lastDay || [0, 6].includes(weekday);
      button.setAttribute('aria-label', labelDate(key));
      button.setAttribute('aria-pressed', String(key === selectedDay));
      button.addEventListener('click', () => {
        if (selectedDay === key) return;
        selectedDay = key;
        selectedStart = null;
        selectButton(grid, button);
        renderTimes();
      });
      grid.append(button);
    }
    byId('prev-month').disabled = monthKey(displayMonth) <= today.slice(0, 7);
    byId('next-month').disabled = monthKey(displayMonth) >= lastDay.slice(0, 7);
  }
  function renderTimes() {
    byId('selected-date-label').textContent = labelDate(selectedDay);
    const options = byId('time-options');
    options.replaceChildren();
    const timeZone = byId('booking-zone').value;
    const localDate = dateKeyFormatter(timeZone);
    const timeLabel = new Intl.DateTimeFormat('en-GB', {
      hour: '2-digit', minute: '2-digit', hour12: true, timeZone
    });
    const localDay = new Intl.DateTimeFormat('en-GB', {
      weekday: 'short', day: 'numeric', month: 'short', timeZone
    });
    const fullLabel = new Intl.DateTimeFormat('en-GB', {
      dateStyle: 'full', timeStyle: 'short', timeZone
    });
    for (let minutes = 600; minutes <= 1050; minutes += 30) {
      const hour = String(Math.floor(minutes / 60)).padStart(2, '0');
      const minute = String(minutes % 60).padStart(2, '0');
      const start = new Date(`${selectedDay}T${hour}:${minute}:00+05:30`);
      if (start <= new Date()) continue;
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'time-slot';
      button.textContent = timeLabel.format(start);
      if (dateKey(start, localDate) !== selectedDay) {
        const day = document.createElement('span');
        day.className = 'slot-day';
        day.textContent = localDay.format(start);
        button.append(day);
      }
      button.setAttribute('aria-pressed', String(selectedStart?.getTime() === start.getTime()));
      button.setAttribute('aria-label', fullLabel.format(start));
      button.addEventListener('click', () => {
        selectedStart = start;
        selectButton(options, button);
        byId('continue-booking').disabled = false;
      });
      options.append(button);
    }
    if (!options.children.length) {
      const note = document.createElement('p'); note.className = 'no-times'; note.textContent = 'Please choose another date.'; options.append(note);
    }
    byId('continue-booking').disabled = !selectedStart;
  }
  function changeMonth(delta) { displayMonth.setUTCMonth(displayMonth.getUTCMonth() + delta); renderCalendar(); }
  byId('prev-month').addEventListener('click', () => changeMonth(-1));
  byId('next-month').addEventListener('click', () => changeMonth(1));
  byId('booking-zone').addEventListener('change', renderTimes);
  byId('continue-booking').addEventListener('click', () => {
    if (!selectedStart) return;
    const zone = byId('booking-zone').value;
    byId('meeting-summary').textContent = new Intl.DateTimeFormat('en-GB', { dateStyle: 'full', timeStyle: 'short', timeZone: zone }).format(selectedStart) + ` · ${zone} · 30 min`;
    byId('booking-picker').hidden = true;
    byId('booking-details').hidden = false;
    byId('booking-name').focus();
  });
  byId('booking-back').addEventListener('click', () => {
    byId('booking-picker').hidden = false; byId('booking-details').hidden = true; byId('continue-booking').focus();
  });
  const form = byId('meeting-form');
  function getRequest() {
    if (!form.reportValidity() || !selectedStart) return null;
    if (selectedStart <= new Date()) {
      byId('booking-status').textContent = 'That time has passed. Please choose another time.'; return null;
    }
    const data = new FormData(form);
    const name = String(data.get('name')).trim(), company = String(data.get('company')).trim();
    if (!name || !company) { byId('booking-status').textContent = 'Please add your name and company.'; return null; }
    const title = `Inframan demo · ${company}`;
    const details = [`Meeting request — awaiting confirmation from Naman.`, '', `Name: ${name}`, `Work email: ${String(data.get('email')).trim()}`, `Company: ${company}`, `Cloud: ${data.get('cloud')}`, '', `What we would like to discuss:`, String(data.get('notes') || 'DevOps automation and our current infrastructure.'), '', `Please confirm the time and share a video call link.`, `Contact: ${host}`].join('\n');
    const end = new Date(selectedStart.getTime() + 30 * 60000);
    return { title, details, start: selectedStart, end };
  }
  const stamp = date => date.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}Z$/, 'Z');
  form.addEventListener('submit', event => {
    event.preventDefault();
    const request = getRequest();
    if (!request) return;
    const url = new URL('https://calendar.google.com/calendar/render');
    url.search = new URLSearchParams({ action: 'TEMPLATE', text: request.title, dates: `${stamp(request.start)}/${stamp(request.end)}`, details: request.details, add: host, ctz: byId('booking-zone').value }).toString();
    window.open(url.toString(), '_blank', 'noopener,noreferrer');
    byId('booking-status').textContent = 'Complete the invitation in Google Calendar and choose to send it to Naman. This meeting is awaiting confirmation.';
  });
  byId('email-request').addEventListener('click', () => {
    const request = getRequest();
    if (!request) return;
    const preferred = new Intl.DateTimeFormat('en-GB', { dateStyle: 'full', timeStyle: 'short', timeZone: 'Asia/Kolkata' }).format(request.start);
    window.location.href = `mailto:${host}?` + new URLSearchParams({ subject: request.title, body: request.details + '\n\nPreferred time: ' + preferred + ' IST\nDuration: 30 minutes' }).toString().replace(/\+/g, '%20');
    byId('booking-status').textContent = 'Review and send the request in your email app. Naman will confirm the time.';
  });
  renderCalendar();
  renderTimes();
  byId('booking-picker').hidden = false;
})();
