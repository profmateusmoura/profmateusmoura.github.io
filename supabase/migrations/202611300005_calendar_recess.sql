begin;
alter table public.school_days add column non_teaching_kind text not null default 'feriado'
  check (non_teaching_kind in ('feriado','recesso'));

create function public.replace_non_teaching_days_bulk(
  p_year integer, p_semester integer, p_kind text, p_dates jsonb, p_previous jsonb
) returns void language plpgsql set search_path = ''
as $$
declare current_dates jsonb;
begin
  if not public.can_manage_school_calendar() then
    raise exception 'Esta conta não tem permissão para editar o calendário.' using errcode='42501';
  end if;
  if p_kind is null or p_kind not in ('feriado','recesso')
     or p_year is null or p_year not between 2000 and 2100
     or p_semester is null or p_semester not in (1,2)
     or jsonb_typeof(p_dates) is distinct from 'object'
     or jsonb_typeof(p_previous) is distinct from 'object' then
    raise exception 'Confira o tipo de dia, ano e semestre.';
  end if;
  if exists(select 1 from jsonb_each_text(p_dates) as entry(day,name)
    where day !~ '^\d{4}-\d{2}-\d{2}$' or extract(year from day::date)<>p_year
      or (extract(month from day::date)<=6)<>(p_semester=1)
      or name is null or length(trim(name)) not between 1 and 120)
  then raise exception 'Informe datas do semestre e nomes de 1 a 120 caracteres.'; end if;
  lock table public.school_days in share row exclusive mode;
  select coalesce(jsonb_object_agg(school_date::text,holiday_name),'{}'::jsonb)
    into current_dates from public.school_days where school_year=p_year and semester=p_semester
    and holiday_name is not null and non_teaching_kind=p_kind;
  if current_dates is distinct from p_previous then
    raise exception 'O calendário mudou. Atualize antes de salvar.';
  end if;
  if exists(select 1 from public.school_days where p_dates ? school_date::text
    and (teaching_weekday is not null or non_teaching_kind<>p_kind)) then
    raise exception 'Uma data está ocupada. Desmarque-a no tipo atual antes de mudar.';
  end if;
  delete from public.school_days where school_year=p_year and semester=p_semester
    and holiday_name is not null and non_teaching_kind=p_kind and not (p_dates ? school_date::text);
  insert into public.school_days(school_date,school_year,semester,holiday_name,non_teaching_kind)
    select day::date,p_year,p_semester,trim(name),p_kind
    from jsonb_each_text(p_dates) as entry(day,name)
    on conflict(school_date) do update set holiday_name=excluded.holiday_name;
end;
$$;

create or replace function public.replace_school_holidays_bulk(
  p_year integer,p_semester integer,p_holidays jsonb,p_previous jsonb
) returns void language plpgsql set search_path = ''
as $$
begin
  perform public.replace_non_teaching_days_bulk(p_year,p_semester,'feriado',p_holidays,p_previous);
end;
$$;
revoke all on function public.replace_non_teaching_days_bulk(integer,integer,text,jsonb,jsonb) from public,anon;
grant execute on function public.replace_non_teaching_days_bulk(integer,integer,text,jsonb,jsonb) to authenticated;
commit;
