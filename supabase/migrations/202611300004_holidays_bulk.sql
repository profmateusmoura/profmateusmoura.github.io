begin;
create function public.replace_school_holidays_bulk(
  p_year integer, p_semester integer, p_holidays jsonb, p_previous jsonb
) returns void language plpgsql set search_path = ''
as $$
declare
  current_holidays jsonb;
begin
  if not public.can_manage_school_calendar() then
    raise exception 'Esta conta não tem permissão para editar o calendário.' using errcode = '42501';
  end if;
  if p_year is null or p_year not between 2000 and 2100
     or p_semester is null or p_semester not in (1,2)
     or jsonb_typeof(p_holidays) is distinct from 'object'
     or jsonb_typeof(p_previous) is distinct from 'object' then
    raise exception 'Confira o ano, semestre e feriados.';
  end if;
  if exists(select 1 from jsonb_each_text(p_holidays) as entry(day,name)
    where day !~ '^\d{4}-\d{2}-\d{2}$'
      or extract(year from day::date) <> p_year
      or (extract(month from day::date)<=6) <> (p_semester=1)
      or name is null or length(trim(name)) not between 1 and 120
  ) then raise exception 'Informe datas do semestre e nomes de 1 a 120 caracteres.'; end if;
  lock table public.school_days in share row exclusive mode;
  select coalesce(jsonb_object_agg(school_date::text,holiday_name),'{}'::jsonb)
    into current_holidays from public.school_days
    where school_year=p_year and semester=p_semester and holiday_name is not null;
  if current_holidays is distinct from p_previous then
    raise exception 'Os feriados mudaram. Atualize o calendário antes de salvar.';
  end if;
  if exists(select 1 from public.school_days
    where teaching_weekday is not null and p_holidays ? school_date::text) then
    raise exception 'Uma data selecionada já é letiva. Retire-a do dia pedagógico antes de marcar o feriado.';
  end if;
  delete from public.school_days where school_year=p_year and semester=p_semester
    and holiday_name is not null and not (p_holidays ? school_date::text);
  insert into public.school_days(school_date,school_year,semester,holiday_name)
    select day::date,p_year,p_semester,trim(name)
    from jsonb_each_text(p_holidays) as entry(day,name)
    on conflict(school_date) do update set holiday_name=excluded.holiday_name;
end;
$$;
revoke all on function public.replace_school_holidays_bulk(integer,integer,jsonb,jsonb) from public, anon;
grant execute on function public.replace_school_holidays_bulk(integer,integer,jsonb,jsonb) to authenticated;
commit;
