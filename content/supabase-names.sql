-- Names list for the course site (same Supabase project: sdaia-courses).
-- Run once in the SQL editor, AFTER content/supabase-schema.sql from the CV course,
-- which is already in place. Safe to run again. Nothing in the CV data changes.
--
-- What it adds
--   people        one row per student per course run
--   class_codes   the short code students type once per browser
--   Student functions   get_names, add_name            (need the class code)
--   Teacher functions   admin_*                         (need the instructor password)
-- The tables themselves cannot be read or written with the public key.

create table if not exists public.class_codes (
  course text not null check (char_length(course) <= 40),
  cohort text not null check (char_length(cohort) <= 40),
  code   text not null check (char_length(code) between 4 and 20),
  primary key (course, cohort)
);

create table if not exists public.people (
  id         uuid primary key default gen_random_uuid(),
  course     text not null check (char_length(course) <= 40),
  cohort     text not null check (char_length(cohort) <= 40),
  name       text not null check (char_length(name) between 2 and 80),
  name_key   text not null,
  added_by   text not null default 'student' check (added_by in ('student', 'teacher')),
  created_at timestamptz not null default now(),
  unique (course, cohort, name_key)
);

alter table public.class_codes enable row level security;
alter table public.people      enable row level security;
revoke all on public.class_codes from anon, authenticated;
revoke all on public.people      from anon, authenticated;

-- "  ahmed   ALI " and "Ahmed Ali" are the same person.
create or replace function public.clean_name(raw text) returns text
language sql immutable as $$
  select btrim(regexp_replace(coalesce(raw, ''), '[[:space:]]+', ' ', 'g'))
$$;

create or replace function public.check_class(p_course text, p_cohort text, p_code text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from class_codes c where c.course = p_course and c.cohort = p_cohort
                 and lower(c.code) = lower(btrim(coalesce(p_code, '')))) then
    perform pg_sleep(0.5);
    raise exception 'wrong class code';
  end if;
end $$;

create or replace function public.check_teacher(pass text) returns void
language plpgsql security definer set search_path = public, extensions as $$
begin
  if not exists (select 1 from instructor_secret s where s.pass_hash = extensions.crypt(coalesce(pass, ''), s.pass_hash)) then
    perform pg_sleep(1);
    raise exception 'wrong password';
  end if;
end $$;

-- ------------------------------------------------------------- students
create or replace function public.get_names(p_course text, p_cohort text, p_code text)
returns table (name text)
language plpgsql security definer set search_path = public as $$
begin
  perform check_class(p_course, p_cohort, p_code);
  return query select p.name from people p where p.course = p_course and p.cohort = p_cohort order by p.name_key;
end $$;

-- Returns the stored spelling, so a second "ahmed ali" gets the first "Ahmed Ali" back.
create or replace function public.add_name(p_course text, p_cohort text, p_code text, p_name text)
returns text
language plpgsql security definer set search_path = public as $$
declare n text := clean_name(p_name); found_name text;
begin
  perform check_class(p_course, p_cohort, p_code);
  if char_length(n) not between 2 and 80 then raise exception 'name must be 2 to 80 characters'; end if;
  if (select count(*) from people p where p.course = p_course and p.cohort = p_cohort) >= 200 then
    raise exception 'the list is full, ask your instructor';
  end if;
  insert into people (course, cohort, name, name_key) values (p_course, p_cohort, n, lower(n))
  on conflict (course, cohort, name_key) do nothing;
  select p.name into found_name from people p
    where p.course = p_course and p.cohort = p_cohort and p.name_key = lower(n);
  return found_name;
end $$;

-- ------------------------------------------------------------- teacher
create or replace function public.admin_set_code(pass text, p_course text, p_cohort text, p_code text)
returns void
language plpgsql security definer set search_path = public as $$
begin
  perform check_teacher(pass);
  insert into class_codes values (p_course, p_cohort, btrim(p_code))
  on conflict (course, cohort) do update set code = excluded.code;
end $$;

create or replace function public.admin_list_names(pass text, p_course text, p_cohort text)
returns table (name text, added_by text, created_at timestamptz)
language plpgsql security definer set search_path = public as $$
begin
  perform check_teacher(pass);
  return query select p.name, p.added_by, p.created_at from people p
    where p.course = p_course and p.cohort = p_cohort order by p.name_key;
end $$;

-- p_names: separated by commas, Arabic commas or new lines. Returns how many were new.
create or replace function public.admin_add_names(pass text, p_course text, p_cohort text, p_names text)
returns int
language plpgsql security definer set search_path = public as $$
declare added int;
begin
  perform check_teacher(pass);
  insert into people (course, cohort, name, name_key, added_by)
  select distinct on (lower(clean_name(x))) p_course, p_cohort, clean_name(x), lower(clean_name(x)), 'teacher'
  from regexp_split_to_table(coalesce(p_names, ''), E'[,\u060C\n\r]+') x
  where char_length(clean_name(x)) between 2 and 80
  on conflict (course, cohort, name_key) do nothing;
  get diagnostics added = row_count;
  return added;
end $$;

-- Takes the name off the list. Work already submitted under it stays in the results.
create or replace function public.admin_remove_name(pass text, p_course text, p_cohort text, p_name text)
returns int
language plpgsql security definer set search_path = public as $$
declare gone int;
begin
  perform check_teacher(pass);
  delete from people where course = p_course and cohort = p_cohort and name_key = lower(clean_name(p_name));
  get diagnostics gone = row_count;
  return gone;
end $$;

-- Two spellings, one student: moves the work from the wrong name to the right one.
create or replace function public.admin_merge_names(pass text, p_course text, p_cohort text, p_from text, p_to text)
returns int
language plpgsql security definer set search_path = public as $$
declare target text; moved int;
begin
  perform check_teacher(pass);
  select p.name into target from people p
    where p.course = p_course and p.cohort = p_cohort and p.name_key = lower(clean_name(p_to));
  if target is null then raise exception 'the name to keep is not on the list'; end if;
  if lower(clean_name(p_from)) = lower(clean_name(p_to)) then raise exception 'these are the same name'; end if;
  update submissions set name = target
    where course = p_course and cohort = p_cohort and lower(clean_name(name)) = lower(clean_name(p_from));
  get diagnostics moved = row_count;
  delete from people where course = p_course and cohort = p_cohort and name_key = lower(clean_name(p_from));
  return moved;
end $$;

-- ------------------------------------------------------------- who may call what
revoke all on function public.clean_name(text), public.check_class(text, text, text), public.check_teacher(text)
  from public, anon, authenticated;
revoke all on function
  public.get_names(text, text, text), public.add_name(text, text, text, text),
  public.admin_set_code(text, text, text, text), public.admin_list_names(text, text, text),
  public.admin_add_names(text, text, text, text), public.admin_remove_name(text, text, text, text),
  public.admin_merge_names(text, text, text, text, text) from public;
grant execute on function
  public.get_names(text, text, text), public.add_name(text, text, text, text),
  public.admin_set_code(text, text, text, text), public.admin_list_names(text, text, text),
  public.admin_add_names(text, text, text, text), public.admin_remove_name(text, text, text, text),
  public.admin_merge_names(text, text, text, text, text) to anon, authenticated;

-- The class code is NOT written here, because this repo is public.
-- Set it once on the results page (Names tab), or run this line in the SQL editor with your own code:
--   insert into public.class_codes values ('llm', '2026-12-27', 'YOUR-CODE') on conflict (course, cohort) do update set code = excluded.code;
