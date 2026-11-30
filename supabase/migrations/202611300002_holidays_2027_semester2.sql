begin;
insert into public.school_days(school_date,school_year,semester,teaching_weekday,holiday_name)
values
('2027-09-07',2027,2,null,'Independência do Brasil'),
('2027-10-12',2027,2,null,'Padroeira do Brasil'),
('2027-11-02',2027,2,null,'Finados'),
('2027-11-15',2027,2,null,'Proclamação da República'),
('2027-11-20',2027,2,null,'Consciência Negra'),
('2027-12-08',2027,2,null,'Imaculada Conceição'),
('2027-12-25',2027,2,null,'Natal')
on conflict(school_date) do update
set holiday_name=excluded.holiday_name,teaching_weekday=null;
commit;
