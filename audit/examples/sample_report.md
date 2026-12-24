# Pre-launch security review: Demo app (deliberately insecure sample)

Scanned 1 SQL files and 1 source/config files. 5 items to verify.

## 1. [Critical] `VITE_SUPABASE_SERVICE_ROLE_KEY` would expose a secret in the browser bundle

- Location: `src/client.ts:3`
- Fix: Remove the public prefix, use it only on the server, and rotate the key.

## 2. [High] Policy `edit posts` allows unrestricted UPDATE on `public.posts`

- Location: `migrations/001_init.sql:11`
- Fix: Replace `true` with an ownership check such as `(select auth.uid()) = user_id`.

## 3. [High] Row Level Security is not enabled on `public.invoices`

- Location: `migrations/001_init.sql:3`
- Fix: Enable RLS and add per-user policies. Until then, access depends only on table grants.

## 4. [Medium] SECURITY DEFINER function `public.is_admin` has no fixed search_path

- Location: `migrations/001_init.sql:13`
- Fix: Add `SET search_path = ''`, qualify object names, and check who may EXECUTE it.

## 5. [Review] Policy `read posts` lets every permitted role read all rows of `public.posts`

- Location: `migrations/001_init.sql:10`
- Fix: Fine for public content; restrict it if rows contain personal or paid data.

## Scope and limits

Static review of the files supplied. It does not see changes made directly in the Supabase dashboard, live grants, storage settings or business logic. It is not a penetration test and cannot guarantee that no vulnerabilities remain.
