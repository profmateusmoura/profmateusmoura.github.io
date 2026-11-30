begin;

-- Anotações podem coexistir com dias letivos, feriados e recesso.
create table if not exists public.school_calendar_events (
  event_date date not null,
  school_year integer not null check (school_year between 2000 and 2100),
  semester integer not null check (semester in (1, 2)),
  description text not null check (length(trim(description)) between 1 and 120),
  primary key (event_date, semester),
  check (extract(year from event_date) = school_year),
  check ((semester = 1 and extract(month from event_date) between 1 and 7)
      or (semester = 2 and extract(month from event_date) between 7 and 12))
);
create index if not exists school_calendar_events_period_idx
  on public.school_calendar_events(school_year, semester, event_date);
alter table public.school_calendar_events enable row level security;
revoke all on public.school_calendar_events from public, anon, authenticated;
grant select, insert, update, delete on public.school_calendar_events to authenticated;

drop policy if exists "staff read calendar events" on public.school_calendar_events;
create policy "staff read calendar events" on public.school_calendar_events for select to authenticated
using ((select public.pje_can_enter()) and (
  (select public.can_manage_school_calendar()) or exists (
    select 1 from public.user_profiles where user_id = (select auth.uid())
      and app_role in ('docente', 'coordenacao')
  )
));
drop policy if exists "calendar editors manage events" on public.school_calendar_events;
create policy "calendar editors manage events" on public.school_calendar_events for all to authenticated
using ((select public.can_manage_school_calendar()))
with check ((select public.can_manage_school_calendar()));

create or replace function public.replace_school_calendar_events_bulk(
  p_year integer, p_semester integer, p_events jsonb, p_previous jsonb
) returns void language plpgsql set search_path = '' as $$
declare current_events jsonb;
begin
  if not public.can_manage_school_calendar() then
    raise exception 'Esta conta não tem permissão para editar o calendário.' using errcode='42501';
  end if;
  if p_year is null or p_year not between 2000 and 2100
    or p_semester is null or p_semester not in (1, 2)
    or jsonb_typeof(p_events) is distinct from 'object'
    or jsonb_typeof(p_previous) is distinct from 'object' then
    raise exception 'Confira o ano e o semestre.';
  end if;
  if exists(select 1 from jsonb_each_text(p_events) as entry(day, name)
    where day !~ '^\d{4}-\d{2}-\d{2}$' or extract(year from day::date) <> p_year
      or not ((p_semester=1 and extract(month from day::date) between 1 and 7)
           or (p_semester=2 and extract(month from day::date) between 7 and 12))
      or name is null or length(trim(name)) not between 1 and 120) then
    raise exception 'Informe datas do semestre e descrições de 1 a 120 caracteres.';
  end if;
  lock table public.school_calendar_events in share row exclusive mode;
  select coalesce(jsonb_object_agg(event_date::text, description), '{}'::jsonb)
    into current_events from public.school_calendar_events
    where school_year=p_year and semester=p_semester;
  if current_events is distinct from p_previous then
    raise exception 'As anotações mudaram. Atualize antes de salvar.';
  end if;
  delete from public.school_calendar_events where school_year=p_year and semester=p_semester
    and not (p_events ? event_date::text);
  insert into public.school_calendar_events(event_date, school_year, semester, description)
    select day::date, p_year, p_semester, trim(name) from jsonb_each_text(p_events) as entry(day, name)
    on conflict(event_date, semester) do update set description=excluded.description;
end;
$$;
revoke all on function public.replace_school_calendar_events_bulk(integer,integer,jsonb,jsonb) from public, anon;
grant execute on function public.replace_school_calendar_events_bulk(integer,integer,jsonb,jsonb) to authenticated;

commit;
