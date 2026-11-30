begin;

create table app_private.calendar_editor_emails (
  email text primary key check (email = lower(trim(email)))
);
alter table app_private.calendar_editor_emails enable row level security;
revoke all on app_private.calendar_editor_emails from public, anon, authenticated;

create function public.can_manage_school_calendar()
returns boolean language sql stable security definer set search_path = ''
as $$
  select public.pje_can_enter() and (
    app_private.is_coordinator() or exists (
      select 1 from auth.users u
      join app_private.calendar_editor_emails e on e.email = lower(trim(u.email))
      where u.id = auth.uid() and u.email_confirmed_at is not null
    )
  );
$$;
revoke all on function public.can_manage_school_calendar() from public, anon;
grant execute on function public.can_manage_school_calendar() to authenticated;

create policy "calendar editors manage school days"
on public.school_days for all to authenticated
using ((select public.can_manage_school_calendar()))
with check ((select public.can_manage_school_calendar()));

-- As duas operações do calendário continuam verificando a autorização no servidor.
do $$
declare
  signature text;
  definition text;
begin
  foreach signature in array array[
    'public.save_school_days_bulk(integer,integer,integer,date[])',
    'public.replace_school_days_bulk(integer,integer,integer,date[],date[])'
  ] loop
    definition := pg_get_functiondef(signature::regprocedure);
    if position('app_private.is_coordinator()' in definition) = 0 then
      raise exception 'A autorização de % mudou. Revise antes de aplicar.', signature;
    end if;
    definition := replace(definition, 'app_private.is_coordinator()', 'public.can_manage_school_calendar()');
    definition := replace(definition, 'Somente a coordenação pode editar o calendário.',
      'Esta conta não tem permissão para editar o calendário.');
    execute definition;
  end loop;
end;
$$;

insert into app_private.calendar_editor_emails(email)
values ('luciene@etmsl.com.br') on conflict do nothing;
insert into app_private.staff_login_emails(email)
values ('luciene@etmsl.com.br') on conflict do nothing;

commit;
