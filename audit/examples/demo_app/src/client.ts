// DEMO: deliberately insecure sample.
import { createClient } from "@supabase/supabase-js";
export const db = createClient(import.meta.env.VITE_URL, import.meta.env.VITE_SUPABASE_SERVICE_ROLE_KEY);
