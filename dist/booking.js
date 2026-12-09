(() => {
  'use strict';
  const host = 'naman@inframan.cloud';
  const byId = id => document.getElementById(id);
  const calendarZone = 'Asia/Kolkata';
  const zoneSelect = byId('booking-zone');
  const zoneAliases = { 'Asia/Calcutta': 'Asia/Kolkata' };
  function detectVisitorZone() {
    try {
      const raw = Intl.DateTimeFormat().resolvedOptions().timeZone;
      if (!raw) return null;
      const tz = zoneAliases[raw] || raw;
      new Intl.DateTimeFormat('en-GB', { timeZone: tz }).format(new Date());
      return tz;
    } catch {
      return null;
    }
  }
  const detectedZone = detectVisitorZone();
  if (zoneSelect && detectedZone) {
    const existing = [...zoneSelect.options].find(opt => opt.value === detectedZone);
    if (!existing) {
      const option = document.createElement('option');
      option.value = detectedZone;
      option.textContent = `${detectedZone.replace(/_/g, ' ')} (Local time)`;
      zoneSelect.prepend(option);
    }
    zoneSelect.value = detectedZone;
  }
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
    const timeZone = zoneSelect ? zoneSelect.value : calendarZone;
    const sameAsHost = timeZone === calendarZone || timeZone === 'Asia/Calcutta';
    byId('selected-date-label').textContent = sameAsHost
      ? labelDate(selectedDay)
      : `${labelDate(selectedDay)} (IST)`;
    const timePanelNote = document.querySelector('.time-panel > p');
    if (timePanelNote) {
      if (sameAsHost) {
        timePanelNote.textContent = '10:00 am–5:30 pm IST · subject to confirmation';
      } else {
        const shortZone = new Intl.DateTimeFormat('en-GB', {
          timeZone, timeZoneName: 'short'
        }).formatToParts(new Date(`${selectedDay}T12:00:00+05:30`)).find(part => part.type === 'timeZoneName')?.value || timeZone.replace(/_/g, ' ');
        timePanelNote.textContent = `Host hours: 10:00 am–5:30 pm IST · shown in ${shortZone} · subject to confirmation`;
      }
    }
    const options = byId('time-options');
    options.replaceChildren();
    const localDate = dateKeyFormatter(timeZone);
    const timeLabel = new Intl.DateTimeFormat('en-GB', {
      hour: '2-digit', minute: '2-digit', hour12: true, timeZone
    });
    const localDay = new Intl.DateTimeFormat('en-GB', {
      weekday: 'short', day: 'numeric', month: 'short', timeZone
    });
    const fullDate = new Intl.DateTimeFormat('en-GB', { dateStyle: 'full', timeZone });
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
        button.append(' ', day);
      }
      button.setAttribute('aria-pressed', String(selectedStart?.getTime() === start.getTime()));
      button.setAttribute('aria-label', `${button.textContent} · ${fullDate.format(start)} · ${timeZone}`);
      button.addEventListener('click', () => {
        selectedStart = start;
        selectButton(options, button);
        byId('continue-booking').disabled = false;
      });
      options.append(button);
    }
    if (!options.children.length) {
      const note = document.createElement('p');
      note.className = 'no-times';
      note.textContent = 'Please choose another date.';
      options.append(note);
    }
    byId('continue-booking').disabled = !selectedStart;
  }
  function changeMonth(delta) { displayMonth.setUTCMonth(displayMonth.getUTCMonth() + delta); renderCalendar(); }
  byId('prev-month').addEventListener('click', () => changeMonth(-1));
  byId('next-month').addEventListener('click', () => changeMonth(1));
  zoneSelect?.addEventListener('change', renderTimes);
  byId('continue-booking').addEventListener('click', () => {
    if (!selectedStart) return;
    const zone = zoneSelect ? zoneSelect.value : calendarZone;
    byId('meeting-summary').textContent = new Intl.DateTimeFormat('en-GB', { dateStyle: 'full', timeStyle: 'short', timeZone: zone }).format(selectedStart) + ` · ${zone} · 30 min`;
    byId('booking-picker').hidden = true;
    byId('booking-details').hidden = false;
    byId('booking-name').focus();
  });
  byId('booking-back').addEventListener('click', () => {
    byId('booking-picker').hidden = false; byId('booking-details').hidden = true; byId('continue-booking').focus();
  });
  const form = byId('meeting-form');
  const entry = location.pathname === '/no-marketing/' ? 'briefing' : 'walkthrough';
  if (entry === 'walkthrough') {
    window.dataLayer?.push({event: 'walkthrough_page_view', entry});
  }
  function recordHandoff(method) {
    window.dataLayer?.push({event: 'walkthrough_handoff', method, entry});
  }
  document.querySelectorAll('.booking-alternate a[href^="mailto:"]').forEach(link => {
    link.addEventListener('click', () => recordHandoff('email'));
  });
  function getRequest() {
    if (!form.reportValidity() || !selectedStart) return null;
    if (selectedStart <= new Date()) {
      byId('booking-status').textContent = 'That time has passed. Please choose another time.';
      return null;
    }
    const data = new FormData(form);
    const name = String(data.get('name')).trim();
    if (!name) {
      byId('booking-status').textContent = 'Please add your name.';
      return null;
    }
    const title = `Inframan walkthrough with ${name}`;
    const details = [
      `Meeting request — awaiting confirmation from Naman.`,
      '',
      `Name: ${name}`,
      `Work email: ${String(data.get('email')).trim()}`,
      '',
      `What we would like to discuss:`,
      String(data.get('notes') || 'DevOps automation and our current infrastructure.'),
      '',
      `Please confirm the time and share a video call link.`,
      `Contact: ${host}`
    ].join('\n');
    const end = new Date(selectedStart.getTime() + 30 * 60000);
    return { title, details, start: selectedStart, end };
  }
  function buildMailtoUrl(request) {
    const zone = zoneSelect ? zoneSelect.value : calendarZone;
    const visitorPreferred = new Intl.DateTimeFormat('en-GB', {
      dateStyle: 'full', timeStyle: 'short', timeZone: zone
    }).format(request.start);
    const istPreferred = new Intl.DateTimeFormat('en-GB', {
      dateStyle: 'full', timeStyle: 'short', timeZone: calendarZone
    }).format(request.start);
    const sameAsHost = zone === calendarZone || zone === 'Asia/Calcutta';
    const timeLines = sameAsHost
      ? `Preferred time: ${istPreferred} (${zone})`
      : `Preferred time: ${visitorPreferred} (${zone})\nHost time: ${istPreferred} (IST)`;
    return `mailto:${host}?` + new URLSearchParams({
      subject: request.title,
      body: `${request.details}\n\n${timeLines}\nDuration: 30 minutes`
    }).toString().replace(/\+/g, '%20');
  }
  const stamp = date => date.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}Z$/, 'Z');
  form.addEventListener('submit', event => {
    event.preventDefault();
    const request = getRequest();
    if (!request) return;
    const zone = zoneSelect ? zoneSelect.value : calendarZone;
    const url = new URL('https://calendar.google.com/calendar/render');
    url.search = new URLSearchParams({
      action: 'TEMPLATE',
      text: request.title,
      dates: `${stamp(request.start)}/${stamp(request.end)}`,
      details: request.details,
      add: host,
      ctz: zone
    }).toString();
    const calHref = url.toString();
    const mailHref = buildMailtoUrl(request);
    recordHandoff('calendar');
    window.open(calHref, '_blank', 'noopener,noreferrer');
    const statusEl = byId('booking-status');
    statusEl.replaceChildren();
    const msg = document.createTextNode('Review and send the invitation in Google Calendar. You can reopen it or use email. Naman will confirm the meeting time.');
    const linksWrap = document.createElement('span');
    linksWrap.className = 'booking-status-links';
    const calLink = document.createElement('a');
    calLink.href = calHref;
    calLink.target = '_blank';
    calLink.rel = 'noopener noreferrer';
    calLink.textContent = 'Open Google Calendar invitation';
    calLink.addEventListener('click', () => recordHandoff('calendar'));
    const emailLink = document.createElement('a');
    emailLink.href = mailHref;
    emailLink.textContent = `Send email request (${zone})`;
    emailLink.addEventListener('click', () => recordHandoff('email'));
    linksWrap.append(calLink, emailLink);
    statusEl.append(msg, linksWrap);
  });
  byId('email-request').addEventListener('click', () => {
    const request = getRequest();
    if (!request) return;
    const mailHref = buildMailtoUrl(request);
    recordHandoff('email');
    window.location.href = mailHref;
    const statusEl = byId('booking-status');
    statusEl.replaceChildren();
    statusEl.append(document.createTextNode('Review and send the request in your email app. Naman will confirm the time. '));
    const retryLink = document.createElement('a');
    retryLink.href = mailHref;
    retryLink.textContent = 'Open email draft again';
    retryLink.addEventListener('click', () => recordHandoff('email'));
    statusEl.append(retryLink);
  });
  renderCalendar();
  renderTimes();
})();
