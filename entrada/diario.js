function setupSchoolDiary(client, role) {
  const find = (id) => document.getElementById(id);
  const weekdays = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta'];
  const statuses = {
    presente: 'Presente', ausente: 'Ausente', atraso: 'Atraso', justificada: 'Falta justificada',
  };
  const zone = 'America/Sao_Paulo';
  const timeFormat = new Intl.DateTimeFormat('pt-BR', {
    timeZone: zone, hour: '2-digit', minute: '2-digit', hourCycle: 'h23',
  });
  const dateFormat = new Intl.DateTimeFormat('pt-BR', { timeZone: 'UTC', dateStyle: 'full' });
  const year = find('cal-ano');
  const semester = find('cal-semestre');
  let batchWeekday = null;
  const batch = new Set();
  const holidayNames = new Map();
  const coordinator = role === 'coordenacao' || role === 'calendario';
  let calendarReady = false;
  let savingCalendar = false;
  const group = find('chamada-turma');
  const lessonDay = find('chamada-dia');
  const lessonTime = find('chamada-hora');
  const lessonForm = find('chamada-form');
  const calendarStatus = find('cal-estado');
  const attendanceStatus = find('chamada-estado');
  let days = [];
  let calendarEvents = {};
  let eventsReady = false;
  let loaded = null;
  let calendarRequest = 0;
  let rosterRequest = 0;

  function expect(result) {
    if (result.error) throw result.error;
    return result.data;
  }

  function item(text) {
    const node = document.createElement('li');
    node.textContent = text;
    return node;
  }

  function dayLabel(row) {
    const label = dateFormat.format(new Date(row.school_date + 'T00:00:00Z'));
    return label + (row.holiday_name ? ' · ' + (row.non_teaching_kind === 'recesso' ? 'recesso: ' : 'feriado: ') + row.holiday_name
      : ' · horário de ' + weekdays[row.teaching_weekday - 1].toLowerCase());
  }

  function savedDates() {
    if (batchWeekday === null) return [];
    return days.filter(row => Number(row.semester) === Number(semester.value) && row.teaching_weekday === batchWeekday)
      .map(row => row.school_date).sort();
  }

  function savedHolidays() {
    if (batchWeekday === -2) return calendarEvents;
    return Object.fromEntries(days.filter(row => Number(row.semester) === Number(semester.value) && row.holiday_name && (row.non_teaching_kind || 'feriado') === (batchWeekday === -1 ? 'recesso' : 'feriado')).map(row => [row.school_date, row.holiday_name]));
  }

  function renderHolidayNames() {
    const list = find('cal-feriados');
    list.hidden = batchWeekday !== 0 && batchWeekday !== -2;
    list.replaceChildren();
    if (batchWeekday !== 0 && batchWeekday !== -2) return;
    for (const date of [...batch].sort()) {
      const label = document.createElement('label');
      label.textContent = dateFormat.format(new Date(date + 'T00:00:00Z'));
      const input = document.createElement('input');
      input.required = true;
      input.maxLength = 120;
      input.value = holidayNames.get(date) || '';
      input.placeholder = batchWeekday === -2 ? 'Ex.: Conselho de classe, estudos orientados ou reunião' : 'Nome do feriado';
      input.disabled = savingCalendar;
      input.oninput = () => {
        holidayNames.set(date, input.value);
        if (batchWeekday === -2) updateEventMarker(find('cal-date-' + date), date);
        updateBatch();
      };
      label.append(input);
      list.append(label);
    }
  }

  function resetBatch() {
    batch.clear();
    holidayNames.clear();
    if (batchWeekday !== null && batchWeekday <= 0) {
      Object.entries(savedHolidays()).forEach(([date, name]) => {
        batch.add(date); holidayNames.set(date, name);
      });
      return;
    }
    savedDates().forEach(date => batch.add(date));
  }

  function gridDates() {
    const startMonth = semester.value === '1' ? 0 : 6;
    return Array.from({ length: semester.value === '1' ? 7 : 6 }, (_, offset) => {
      const month = startMonth + offset;
      const start = new Date(Date.UTC(Number(year.value), month, 1));
      const size = new Date(Date.UTC(Number(year.value), month + 1, 0)).getUTCDate();
      return { start, dates: Array.from({ length: size }, (_, i) =>
        new Date(Date.UTC(Number(year.value), month, i + 1))) };
    });
  }

  function hasCalendarChanges() {
    if (!calendarReady || batchWeekday === null) return false;
    const holidayMode = batchWeekday !== null && batchWeekday <= 0;
    const saved = holidayMode ? Object.keys(savedHolidays()).sort() : savedDates();
    return saved.length !== batch.size || saved.some(date => !batch.has(date)) ||
      (holidayMode && saved.some(date => holidayNames.get(date) !== savedHolidays()[date]));
  }

  function updatePeriodNavigation() {
    const period = (Number(year.value) - 2000) * 2 + Number(semester.value) - 1;
    find('cal-periodo').textContent = semester.value + 'º semestre de ' + year.value;
    find('cal-anterior').disabled = savingCalendar || period <= 0;
    find('cal-proximo').disabled = savingCalendar || period >= 201;
  }

  function updateBatch() {
    updatePeriodNavigation();
    const namedMode = batchWeekday !== null && batchWeekday <= 0;
    const saved = namedMode ? Object.keys(savedHolidays()).sort() : savedDates();
    const changed = hasCalendarChanges();
    const invalidNames = namedMode && batchWeekday !== -1 && [...batch].some(date => {
      const name = (holidayNames.get(date) || '').trim();
      return !name || name.length > 120;
    });
    const message = batchWeekday === null ? 'Escolha um dia pedagógico, Feriados, Recesso ou Outros motivos para editar as datas.'
      : batchWeekday === -2 ? batch.size + ' data(s) com outros motivos. Estas anotações não alteram a contagem de dias letivos.'
      : batchWeekday === -1 ? batch.size + ' dia(s) de recesso selecionado(s). Basta marcar as datas; não é necessário preencher descrição.'
      : batchWeekday === 0 ? batch.size + ' feriado(s) selecionado(s)'
      : batch.size + '/18 datas selecionadas · ' + saved.length + ' já salvas.';
    find('cal-selecao').textContent = message + (invalidNames ? ' Preencha a descrição de cada data (até 120 caracteres) para salvar.' : '');
    find('cal-salvar-lote').disabled = savingCalendar || !calendarReady || batchWeekday === null || !changed || invalidNames || (!namedMode && batch.size > 18) || (batchWeekday === -2 && !eventsReady);
    for (const control of find('cal-lote-dia').children) control.disabled = savingCalendar || (control.dataset.mode === '-2' && !eventsReady);
  }

  function updateEventMarker(tile, date) {
    if (!tile) return;
    tile.querySelector('.calendar-event-marker')?.remove();
    const description = batchWeekday === -2
      ? (batch.has(date) ? holidayNames.get(date) || 'Outro motivo: preencha a descrição' : '')
      : calendarEvents[date];
    tile.title = tile.dataset.baseLabel + (description ? ' · ' + description : '');
    tile.setAttribute('aria-label', tile.title);
    if (description) {
      const marker = document.createElement('span');
      marker.className = 'calendar-event-marker';
      marker.textContent = '●';
      marker.setAttribute('aria-hidden', 'true');
      tile.append(marker);
    }
  }

  function renderSemester() {
    const container = find('cal-meses');
    container.replaceChildren();
    if (!calendarReady) return;
    const known = new Map(days.map(row => [row.school_date, row]));
    for (const { start, dates } of gridDates()) {
      const month = document.createElement('section');
      const title = document.createElement('h4');
      title.textContent = new Intl.DateTimeFormat('pt-BR', { month: 'long', year: 'numeric', timeZone: 'UTC' }).format(start);
      const grid = document.createElement('div');
      grid.className = 'calendar-grid';
      for (const name of ['Dom', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb']) {
        const header = document.createElement('span');
        header.textContent = name;
        grid.append(header);
      }
      for (let i = 0; i < start.getUTCDay(); i++) grid.append(document.createElement('span'));
      for (const date of dates) {
        const value = date.toISOString().slice(0, 10);
        const row = known.get(value);
        const currentSemester = !row || Number(row.semester) === Number(semester.value);
        const selectable = coordinator && batchWeekday !== null && ((batchWeekday === -2 && eventsReady) ||
          (currentSemester && (!row || ((batchWeekday === 0 || batchWeekday === -1)
            ? Boolean(row.holiday_name) && (row.non_teaching_kind || 'feriado') === (batchWeekday === -1 ? 'recesso' : 'feriado')
            : row.teaching_weekday === batchWeekday))));
        const tile = document.createElement(selectable ? 'button' : 'span');
        tile.textContent = date.getUTCDate();
        tile.title = row ? dayLabel(row) + (Number(row.semester) !== Number(semester.value) ? ' · pertence ao ' + row.semester + 'º semestre' : '') : dateFormat.format(date);
        tile.id = 'cal-date-' + value;
        tile.dataset.baseLabel = tile.title;
        updateEventMarker(tile, value);
        if (row) tile.className = row.holiday_name ? (row.non_teaching_kind === 'recesso' ? 'calendar-recess' : 'calendar-holiday') : 'calendar-teaching weekday-' + row.teaching_weekday;
        if (selectable) {
          tile.type = 'button';
          tile.setAttribute('aria-pressed', String(batch.has(value)));
          tile.onclick = () => {
            if (savingCalendar) return;
            if (batch.has(value)) batch.delete(value);
            else if ((batchWeekday !== null && batchWeekday <= 0) || batch.size < 18) {
              batch.add(value);
              if ((batchWeekday !== null && batchWeekday <= 0) && !holidayNames.has(value)) holidayNames.set(value, batchWeekday === -1 ? 'Recesso' : '');
            }
            else {
              calendarStatus.textContent = 'Retire uma data marcada antes de incluir outra.';
              return;
            }
            calendarStatus.textContent = '';
            tile.setAttribute('aria-pressed', String(batch.has(value)));
            if (batchWeekday === -1) tile.classList.toggle('calendar-recess', batch.has(value));
            if (batchWeekday === 0) tile.classList.toggle('calendar-holiday', batch.has(value));
            updateEventMarker(tile, value);
            renderHolidayNames();
            updateBatch();
          };
        }
        grid.append(tile);
      }
      month.append(title, grid);
      container.append(month);
    }
    renderHolidayNames();
    updateBatch();
  }

  function clearCall() {
    rosterRequest++;
    loaded = null;
    lessonForm.hidden = true;
    attendanceStatus.textContent = '';
  }

  function refreshDayOptions() {
    clearCall();
    const previous = lessonDay.value;
    const eligible = days.filter(row => Number(row.semester) === Number(semester.value) && !row.holiday_name &&
      String(row.school_year) === group.selectedOptions[0]?.dataset.year);
    lessonDay.replaceChildren(new Option('Selecione um dia letivo', ''),
      ...eligible.map(row => new Option(dayLabel(row), row.school_date)));
    if (eligible.some(row => row.school_date === previous)) lessonDay.value = previous;
    if (group.value && !eligible.length) {
      attendanceStatus.textContent = 'Não há dias letivos para essa turma no ano e semestre selecionados.';
    }
  }

  async function refreshCalendar() {
    const version = ++calendarRequest;
    calendarReady = false;
    batch.clear();
    holidayNames.clear();
    renderHolidayNames();
    updateBatch();
    renderSemester();
    days = [];
    refreshDayOptions();
    calendarStatus.textContent = 'Carregando calendário…';
    try {
      if (!Number.isInteger(Number(year.value)) || Number(year.value) < 2000 || Number(year.value) > 2100) throw new Error('Ano inválido');
      const [dayResult, eventResult] = await Promise.all([
        client.from('school_days')
          .select('school_date, school_year, semester, teaching_weekday, holiday_name, non_teaching_kind')
          .eq('school_year', Number(year.value)).order('school_date'),
        client.from('school_calendar_events').select('event_date, description')
          .eq('school_year', Number(year.value)).eq('semester', Number(semester.value)).order('event_date'),
      ]);
      if (version !== calendarRequest) return;
      const rows = expect(dayResult);
      eventsReady = !eventResult.error;
      calendarEvents = Object.fromEntries((eventsReady ? eventResult.data : []).map(row => [row.event_date, row.description]));
      find('cal-eventos-estado').textContent = eventsReady ? '' : 'Outros motivos está indisponível no momento. As demais marcações continuam disponíveis.';
      days = rows;
      resetBatch();
      calendarReady = true;
      renderSemester();
      const totals = weekdays.map((_, i) => rows.filter(row => Number(row.semester) === Number(semester.value) && row.teaching_weekday === i + 1).length);
      calendarStatus.textContent = totals.every(total => total === 18)
        ? 'Calendário completo: 90 dias letivos.' : '';
      refreshDayOptions();
    } catch (error) {
      if (version !== calendarRequest) return;
      calendarStatus.textContent = ['42P01', '42703', 'PGRST204', 'PGRST205'].includes(error.code)
        ? 'Calendário indisponível até a instalação da migração no Supabase.'
        : 'Não foi possível carregar o calendário.';
    }
  }

  find('calendario').hidden = false;
  find('chamada').hidden = false;
  year.value = new Intl.DateTimeFormat('pt-BR', { timeZone: zone, year: 'numeric' }).format();
  const month = new Intl.DateTimeFormat('pt-BR', { timeZone: zone, month: 'numeric' }).format();
  semester.value = Number(month) <= 6 ? '1' : '2';
  function navigateSemester(direction) {
    if (savingCalendar) return;
    const next = (Number(year.value) - 2000) * 2 + Number(semester.value) - 1 + direction;
    if (next < 0 || next > 201) return;
    if (hasCalendarChanges() && !window.confirm('Há alterações não salvas neste semestre. Deseja descartá-las e mudar de semestre?')) return;
    year.value = String(2000 + Math.floor(next / 2));
    semester.value = String(next % 2 + 1);
    refreshCalendar();
  }
  find('cal-anterior').onclick = () => navigateSemester(-1);
  find('cal-proximo').onclick = () => navigateSemester(1);

  if (coordinator) {
    find('cal-lote').hidden = false;
    async function writeCalendar(action, message) {
      savingCalendar = true;
      updateBatch();
      renderHolidayNames();
      try {
        await action();
        await refreshCalendar();
        calendarStatus.textContent = message;
      } catch (error) {
        calendarStatus.textContent = error.message || 'Não foi possível salvar as datas selecionadas.';
      } finally {
        savingCalendar = false;
        renderHolidayNames();
        updateBatch();
      }
    }
    const controls = find('cal-lote-dia');
    [...weekdays, 'Feriados', 'Recesso', 'Outros motivos'].forEach((name, index) => {
      const weekday = index >= 5 ? 5 - index : index + 1;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = name;
      button.dataset.mode = String(weekday);
      button.className = weekday === -2 ? 'calendar-other' : weekday === -1 ? 'calendar-recess' : weekday === 0 ? 'calendar-holiday' : 'calendar-teaching weekday-' + weekday;
      button.setAttribute('aria-pressed', String(weekday === batchWeekday));
      button.onclick = () => {
        if (savingCalendar) return;
        if (hasCalendarChanges() && !window.confirm('Há alterações não salvas. Deseja descartá-las e mudar o tipo de marcação?')) return;
        batchWeekday = weekday === batchWeekday ? null : weekday;
        for (const control of controls.children) {
          control.setAttribute('aria-pressed', String(batchWeekday !== null && control === button));
        }
        resetBatch();
        renderSemester();
      };
      controls.append(button);
    });
    find('cal-lote').onsubmit = (event) => {
      event.preventDefault();
      if (find('cal-salvar-lote').disabled) return;
      writeCalendar(async () => {
        if (batchWeekday === -2) {
          expect(await client.rpc('replace_school_calendar_events_bulk', {
            p_year: Number(year.value), p_semester: Number(semester.value),
            p_events: Object.fromEntries([...batch].map(date => [date, holidayNames.get(date).trim()])),
            p_previous: calendarEvents,
          }));
          return;
        }
        if (batchWeekday === 0 || batchWeekday === -1) {
          expect(await client.rpc('replace_non_teaching_days_bulk', {
            p_year: Number(year.value), p_semester: Number(semester.value),
            p_kind: batchWeekday === -1 ? 'recesso' : 'feriado',
            p_dates: Object.fromEntries([...batch].map(date => [date, (batchWeekday === -1 ? 'Recesso' : holidayNames.get(date).trim())])),
            p_previous: savedHolidays(),
          }));
          return;
        }
        expect(await client.rpc('replace_school_days_bulk', {
          p_year: Number(year.value), p_semester: Number(semester.value),
          p_weekday: batchWeekday, p_dates: [...batch].sort(), p_previous: savedDates(),
        }));
      }, 'Datas marcadas salvas.');
    };
  }

  group.onchange = refreshDayOptions;
  lessonDay.onchange = lessonTime.onchange = clearCall;
  find('chamada-busca').onsubmit = async (event) => {
    event.preventDefault();
    clearCall();
    const version = rosterRequest;
    const selection = { classId: group.value, date: lessonDay.value, time: lessonTime.value };
    attendanceStatus.textContent = 'Carregando chamada…';
    try {
      const [rosterResult, sessionsResult] = await Promise.all([
        client.from('class_memberships').select('user_id, user_profiles(display_name)')
          .eq('class_id', selection.classId).eq('membership_role', 'aluno'),
        client.from('attendance_sessions').select('id, held_at, topic')
          .eq('class_id', selection.classId).eq('school_date', selection.date),
      ]);
      const roster = expect(rosterResult);
      const session = expect(sessionsResult).find(row => timeFormat.format(new Date(row.held_at)) === selection.time);
      const marks = session ? expect(await client.from('attendance_entries').select('student_id, status')
        .eq('session_id', session.id)) : [];
      if (version !== rosterRequest) return;
      if (!roster.length) {
        attendanceStatus.textContent = 'Nenhum aluno matriculado nesta turma.';
        return;
      }
      const saved = new Map(marks.map(row => [row.student_id, row.status]));
      const fields = roster.sort((a, b) => (a.user_profiles?.display_name || '').localeCompare(
        b.user_profiles?.display_name || '', 'pt-BR')).map((student, index) => {
        const label = document.createElement('label');
        label.textContent = student.user_profiles?.display_name || 'Aluno ' + (index + 1);
        const input = document.createElement('select');
        input.name = student.user_id;
        input.required = true;
        input.append(new Option('Selecione a situação', ''));
        Object.entries(statuses).forEach(([value, title]) => input.append(new Option(title, value)));
        input.value = saved.get(student.user_id) || '';
        label.append(input);
        return label;
      });
      find('chamada-alunos').replaceChildren(...fields);
      find('chamada-conteudo').value = session?.topic || '';
      loaded = selection;
      lessonForm.hidden = false;
      attendanceStatus.textContent = session ? 'Chamada existente carregada.' : 'Marque a situação de cada aluno.';
    } catch {
      if (version === rosterRequest) attendanceStatus.textContent = 'Não foi possível carregar a chamada.';
    }
  };
  find('todos-presentes').onclick = () => {
    find('chamada-alunos').querySelectorAll('select').forEach(input => { input.value = 'presente'; });
  };
  lessonForm.onsubmit = async (event) => {
    event.preventDefault();
    if (!loaded) return;
    const current = loaded;
    const save = lessonForm.querySelector('button:not([type])');
    save.disabled = true;
    try {
      expect(await client.rpc('save_calendar_attendance', {
        p_class: current.classId, p_date: current.date, p_time: current.time,
        p_topic: find('chamada-conteudo').value,
        p_marks: Object.fromEntries([...find('chamada-alunos').querySelectorAll('select')]
          .map(input => [input.name, input.value])),
      }));
      if (loaded === current) attendanceStatus.textContent = 'Chamada salva.';
    } catch {
      if (loaded === current) attendanceStatus.textContent = 'Não foi possível salvar. Recarregue a chamada se a matrícula mudou.';
    } finally {
      save.disabled = false;
    }
  };
  group.addEventListener('diary-classes-updated', refreshDayOptions);
  refreshCalendar();
}
