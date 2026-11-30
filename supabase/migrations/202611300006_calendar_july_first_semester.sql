-- Julho pode encerrar o primeiro semestre ou iniciar o segundo.
-- A chave por data impede duplicidade; não move datas já cadastradas.
begin;

create or replace function public.replace_school_days_bulk(
  p_year integer, p_semester integer, p_weekday integer, p_dates date[], p_previous date[]
)
returns void language plpgsql set search_path = ''
as $$
declare
  current_dates date[];
begin
  if not public.pje_can_enter() or not public.can_manage_school_calendar() then
    raise exception 'Esta conta não tem permissão para editar o calendário.' using errcode = '42501';
  end if;
  if p_year is null or p_year not between 2000 and 2100
     or p_semester is null or p_semester not in (1, 2)
     or p_weekday is null or p_weekday not between 1 and 5
     or p_dates is null or cardinality(p_dates) > 18
     or cardinality(p_dates) <> (select count(distinct d) from unnest(p_dates) d)
     or exists (select 1 from unnest(p_dates) d where extract(year from d) <> p_year
       or not ((p_semester = 1 and extract(month from d) between 1 and 7) or (p_semester = 2 and extract(month from d) between 7 and 12))) then
    raise exception 'Selecione até 18 datas distintas dentro do semestre.';
  end if;
  lock table public.school_days in share row exclusive mode;
  select coalesce(array_agg(school_date order by school_date), array[]::date[])
    into current_dates from public.school_days
    where school_year = p_year and semester = p_semester and teaching_weekday = p_weekday;
  if current_dates is distinct from p_previous then
    raise exception 'O calendário mudou. Atualize a página antes de editar.';
  end if;
  if exists (select 1 from public.school_days
    where school_date = any(p_dates) and not (school_date = any(current_dates))) then
    raise exception 'Uma data selecionada já está ocupada. Atualize o calendário.';
  end if;
  delete from public.school_days
    where school_date = any(current_dates) and not (school_date = any(p_dates));
  insert into public.school_days(school_date, school_year, semester, teaching_weekday)
    select d, p_year, p_semester, p_weekday from unnest(p_dates) d
    where not (d = any(current_dates));
exception when foreign_key_violation then
  raise exception 'Uma das datas removidas já tem chamada registrada. Mantenha essa data na seleção.';
end;
$$;
create or replace function public.replace_non_teaching_days_bulk(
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
      or not ((p_semester=1 and extract(month from day::date) between 1 and 7) or (p_semester=2 and extract(month from day::date) between 7 and 12))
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
    and (semester<>p_semester or school_year<>p_year or teaching_weekday is not null or non_teaching_kind<>p_kind)) then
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


commit;
