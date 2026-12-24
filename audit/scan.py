"""Static pre-launch scan for Supabase apps. Runs locally; sends nothing anywhere.

Usage: python3 -m audit.scan PATH [--name "App name"] > report.md
Findings are leads for a human reviewer, not proof of exploitability.
"""
import argparse
import base64
import json
import re
from pathlib import Path

SKIP = {"node_modules", ".git", "dist", "build", ".next", "coverage"}
CODE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".vue", ".svelte", ".html", ".json", ".toml", ".yml", ".yaml"}
ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Review": 3}

NAME = r'((?:"[^"]+"|\w+)(?:\.(?:"[^"]+"|\w+))?)'
TABLE = re.compile(rf"\bcreate\s+table\s+(?:if\s+not\s+exists\s+)?{NAME}", re.I)
DROP = re.compile(rf"\bdrop\s+table\s+(?:if\s+exists\s+)?{NAME}", re.I)
RLS = re.compile(rf"\balter\s+table\s+(?:if\s+exists\s+)?(?:only\s+)?{NAME}\s+(enable|disable)\s+row\s+level\s+security", re.I)
POLICY = re.compile(rf'\bcreate\s+policy\s+("[^"]+"|\w+)\s+on\s+{NAME}(.*)', re.I | re.S)
FUNC = re.compile(rf"\bcreate\s+(?:or\s+replace\s+)?function\s+{NAME}", re.I)
OPEN = re.compile(r"\b(?:using|check)\s*\(\s*\(?\s*true\s*\)?\s*\)", re.I)
JWT = re.compile(r"\beyJ[\w-]+\.(eyJ[\w-]+)\.[\w-]+")
SECRET = re.compile(r"\b(?:sb_secret_[\w-]{10,}|sk_live_\w{10,}|sk-ant-[\w-]{10,})")
PUBLIC_ENV = re.compile(r"\b(?:NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC)_\w*(?:SERVICE_ROLE|SECRET)\w*")


def table_name(raw):
    """Normalise to schema.table; unqualified names belong to public."""
    parts = [p[1:-1] if p.startswith('"') else p.lower() for p in re.findall(r'"[^"]+"|\w+', raw)]
    return ".".join(parts if len(parts) == 2 else ["public", *parts])


def statements(sql):
    """Yield (line, statement), respecting comments, quotes and $tag$ bodies."""
    token = re.compile(r"--[^\n]*|/\*.*?\*/|'(?:[^']|'')*'|\"[^\"]*\"|(\$\w*\$).*?\1|;", re.S)
    out, pos, start = "", 0, 0

    def emit():
        lead = len(out) - len(out.lstrip())
        return sql.count("\n", 0, start) + out[:lead].count("\n") + 1, out.strip()

    for m in token.finditer(sql):
        out += sql[pos:m.start()]
        text = m.group()
        if text == ";":
            if out.strip():
                yield emit()
            out, start = "", m.end()
        elif text.startswith(("--", "/*")):
            out += "\n" * text.count("\n") or " "
        else:
            out += text
        pos = m.end()
    out += sql[pos:]
    if out.strip():
        yield emit()


def scan_sql(files, root):
    tables, findings = {}, []
    policies = {}
    for path in files:
        where = path.relative_to(root)
        for line, stmt in statements(path.read_text("utf-8", errors="replace")):
            loc = f"{where}:{line}"
            if m := TABLE.match(stmt):
                tables.setdefault(table_name(m[1]), {"loc": loc, "rls": False})
            elif m := DROP.match(stmt):
                tables.pop(table_name(m[1]), None)
            elif m := RLS.match(stmt):
                name = table_name(m[1])
                tables.setdefault(name, {"loc": loc, "rls": False})["rls"] = m[2].lower() == "enable"
            elif m := re.match(rf'drop\s+policy\s+(?:if\s+exists\s+)?("[^"]+"|\w+)\s+on\s+{NAME}', stmt, re.I):
                policies.pop((table_name(m[2]), m[1].strip('"')), None)
            elif m := POLICY.match(stmt):
                policies[(table_name(m[2]), m[1].strip('"'))] = (loc, m[3])
            elif m := FUNC.match(stmt):
                if re.search(r"\bsecurity\s+definer\b", stmt, re.I) and not re.search(r"\bset\s+search_path\b", stmt, re.I):
                    findings.append(("Medium", f"SECURITY DEFINER function `{m[1]}` has no fixed search_path", loc,
                                     "Add `SET search_path = ''`, qualify object names, and check who may EXECUTE it."))
    for name, t in tables.items():
        if name.startswith("public.") and not t["rls"]:
            findings.append(("High", f"Row Level Security is not enabled on `{name}`", t["loc"],
                             "Enable RLS and add per-user policies. Until then, access depends only on table grants."))
    for (table, policy), (loc, body) in policies.items():
        if not OPEN.search(body):
            continue
        cmd = re.search(r"\bfor\s+(select|insert|update|delete|all)\b", body, re.I)
        cmd = cmd[1].lower() if cmd else "all"
        if re.search(r"\bto\s+service_role\b", body, re.I):
            continue
        if cmd == "select":
            findings.append(("Review", f"Policy `{policy}` lets every permitted role read all rows of `{table}`", loc,
                             "Fine for public content; restrict it if rows contain personal or paid data."))
        else:
            findings.append(("High", f"Policy `{policy}` allows unrestricted {cmd.upper()} on `{table}`", loc,
                             "Replace `true` with an ownership check such as `(select auth.uid()) = user_id`."))
    return findings


def jwt_role(payload):
    try:
        data = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        return data.get("role") if isinstance(data, dict) else None
    except ValueError:
        return None


def scan_code(path, root):
    findings = []
    for n, line in enumerate(path.read_text("utf-8", errors="replace").splitlines(), 1):
        loc = f"{path.relative_to(root)}:{n}"  # never echo the secret itself
        if SECRET.search(line) or any(jwt_role(m[1]) == "service_role" for m in JWT.finditer(line)):
            findings.append(("Critical", "Privileged secret key committed to source", loc,
                             "Rotate the key now, then move it to server-side secrets. Deleting the line is not enough."))
        if m := PUBLIC_ENV.search(line):
            findings.append(("Critical", f"`{m[0]}` would expose a secret in the browser bundle", loc,
                             "Remove the public prefix, use it only on the server, and rotate the key."))
    return findings


def scan(root):
    root = Path(root).resolve()
    if not root.is_dir():
        raise SystemExit(f"Not a directory: {root}")
    files = sorted(p for p in root.rglob("*") if p.is_file() and not p.is_symlink()
                   and not SKIP & set(p.relative_to(root).parts))
    sql = [p for p in files if p.suffix == ".sql"]
    code = [p for p in files if p.suffix in CODE or p.name.startswith(".env")]
    findings = scan_sql(sql, root)
    for p in code + sql:
        findings += scan_code(p, root)
    findings.sort(key=lambda f: (ORDER[f[0]], f[2]))
    return findings, len(sql), len(code)


def render(name, findings, sql, code):
    lines = [f"# Pre-launch security review: {name}", "",
             f"Scanned {sql} SQL files and {code} source/config files. {len(findings)} items to verify.", ""]
    if not sql:
        lines += ["**No SQL migrations found: Row Level Security was NOT assessed.**", ""]
    for i, (sev, title, loc, fix) in enumerate(findings, 1):
        lines += [f"## {i}. [{sev}] {title}", "", f"- Location: `{loc}`", f"- Fix: {fix}", ""]
    lines += ["## Scope and limits", "",
              "Static review of the files supplied. It does not see changes made directly in the Supabase "
              "dashboard, live grants, storage settings or business logic. It is not a penetration test and "
              "cannot guarantee that no vulnerabilities remain.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("path")
    p.add_argument("--name", default="app")
    a = p.parse_args()
    print(render(a.name, *scan(a.path)), end="")
