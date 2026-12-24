-- DEMO: deliberately insecure sample, not a real customer app.
create table public.profiles (id uuid primary key, email text);
create table invoices (id bigint primary key, user_id uuid, total numeric);
create table posts (id bigint primary key, user_id uuid, body text);

alter table profiles enable row level security;
alter table posts enable row level security;

create policy "own profile" on profiles for select using ((select auth.uid()) = id);
create policy "read posts" on posts for select using (true);
create policy "edit posts" on posts for update using (true);

create function public.is_admin() returns boolean language sql security definer as $$
  select exists (select 1 from profiles where id = auth.uid());
$$;
