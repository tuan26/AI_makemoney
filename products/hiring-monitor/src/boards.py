"""Read public job boards (Greenhouse, Lever, Ashby) and compare them with the previous run. Stdlib only."""
import hashlib
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone

MAX_BYTES = 40_000_000
SLUG = re.compile(r"^[\w.\- ]{1,100}$")
API = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs?content=true",
    "lever": "https://api.lever.co/v0/postings/{}?mode=json",
    "lever-eu": "https://api.eu.lever.co/v0/postings/{}?mode=json",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}?includeCompensation=true",
}
HOSTS = {"jobs.lever.co": "lever", "jobs.eu.lever.co": "lever-eu", "jobs.ashbyhq.com": "ashby",
         "boards.greenhouse.io": "greenhouse", "job-boards.greenhouse.io": "greenhouse",
         "boards.eu.greenhouse.io": "greenhouse", "job-boards.eu.greenhouse.io": "greenhouse"}


class BoardError(Exception):
    """Shown to the user as the reason a company was skipped. Never charged."""


def parse_company(text):
    """Accept a board URL, `ats:slug`, or a bare slug. Returns the (ats, slug) pairs to try in order."""
    text = str(text).strip()
    if "://" in text or "/" in text:
        url = urllib.parse.urlparse(text if "://" in text else "https://" + text)
        ats = HOSTS.get((url.hostname or "").lower())
        slug = urllib.parse.unquote(url.path.strip("/").split("/")[0])
        if slug == "embed":
            slug = urllib.parse.parse_qs(url.query).get("for", [""])[0]
        candidates = [ats] if ats else []
    elif ":" in text:
        ats, slug = (p.strip() for p in text.split(":", 1))
        candidates = [ats.lower()] if ats.lower() in API else []
    else:
        slug, candidates = text, list(API)
    if not candidates or not SLUG.match(slug) or not slug.strip(". "):
        raise BoardError("Not a Greenhouse, Lever or Ashby board. Use a board URL, or for example greenhouse:acme")
    return [(ats, slug) for ats in candidates]


def http_json(url):
    """Return parsed JSON, or None when the board does not exist."""
    req = urllib.request.Request(url, headers={"User-Agent": "hiring-monitor/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise BoardError(f"Job board returned HTTP {err.code}") from err
    except (OSError, ValueError) as err:
        raise BoardError("Job board could not be reached") from err
    if len(body) > MAX_BYTES:
        raise BoardError("Job board response is too large")
    try:
        return json.loads(body)
    except ValueError as err:
        raise BoardError("Job board did not return valid JSON") from err


def text_of(markup):
    text = html.unescape(html.unescape(markup or ""))
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"</(p|div|li|h\d|ul|ol)>|<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text).replace("\xa0", " ")
    return re.sub(r"\s*\n\s*", "\n", re.sub(r"[ \t]+", " ", text)).strip()


def _job(id, title, url, locations, department, posted, **extra):
    return {"jobId": str(id), "title": (title or "").strip(), "url": url,
            "locations": list(dict.fromkeys(x.strip() for x in locations if x and x.strip())),
            "department": department or None, "postedAt": posted, "team": None, "workplaceType": None,
            "employmentType": None, "salary": None, "description": "", **extra}


def _greenhouse(data):
    for j in data["jobs"]:
        yield _job(j["id"], j.get("title"), j.get("absolute_url"), [(j.get("location") or {}).get("name")],
                   ", ".join(d["name"] for d in j.get("departments") or [] if d.get("name")),
                   j.get("first_published"), description=text_of(j.get("content")))


def _lever(data):
    for j in data:
        c, pay = j.get("categories") or {}, j.get("salaryRange") or {}
        created = j.get("createdAt")
        salary = None
        if pay.get("min") or pay.get("max"):
            salary = {k: pay.get(k) for k in ("min", "max", "currency", "interval")}
        yield _job(j["id"], j.get("text"), j.get("hostedUrl"), c.get("allLocations") or [c.get("location")],
                   c.get("department") or c.get("team"),
                   datetime.fromtimestamp(created / 1000, timezone.utc).isoformat(timespec="seconds") if created is not None else None,
                   team=c.get("team"), workplaceType=j.get("workplaceType"), employmentType=c.get("commitment"),
                   salary=salary, description=(j.get("descriptionPlain") or "").strip())


def _ashby(data):
    for j in data["jobs"]:
        if j.get("isListed") is False:
            continue
        pay = (j.get("compensation") or {}).get("compensationTierSummary")
        places = [j.get("location"), *[s.get("location") for s in j.get("secondaryLocations") or []]]
        yield _job(j["id"], j.get("title"), j.get("jobUrl"), places, j.get("department"), j.get("publishedAt"),
                   team=j.get("team"), workplaceType=j.get("workplaceType") or ("Remote" if j.get("isRemote") else None),
                   employmentType=j.get("employmentType"), salary={"summary": pay} if pay else None,
                   description=(j.get("descriptionPlain") or "").strip())


def fetch_company(text, get=http_json):
    """Return (ats, slug, jobs). A bare slug tries each provider until one has the board."""
    for ats, slug in parse_company(text):
        data = get(API[ats].format(urllib.parse.quote(slug, safe="")))
        if data is None:
            continue
        reader = {"greenhouse": _greenhouse, "ashby": _ashby}.get(ats, _lever)
        try:
            jobs = list(reader(data))
        except (KeyError, TypeError, AttributeError) as err:
            raise BoardError("Job board returned an unexpected format") from err
        if not jobs and len(parse_company(text)) > 1:
            continue  # an empty board under a guessed provider is not evidence of a match
        return ats, slug, jobs
    raise BoardError("No public job board found for this company")


def fingerprint(job):
    """Only fields a reader would call a real change; descriptions are edited too often."""
    core = [job["title"], sorted(job["locations"]), job["department"], job["salary"]]
    return hashlib.sha1(json.dumps(core, sort_keys=True).encode()).hexdigest()[:12]


def compare(jobs, snapshot):
    """Return rows with a `change`. `snapshot` is None on the first run, then {jobId: {...}}."""
    rows = []
    for job in jobs:
        old = (snapshot or {}).get(job["jobId"])
        if snapshot is None:
            change = "baseline"
        elif old is None:
            change = "new"
        else:
            change = "unchanged" if old["fp"] == fingerprint(job) else "changed"
        rows.append({**job, "change": change})
    live = {j["jobId"] for j in jobs}
    for job_id, old in (snapshot or {}).items():
        if job_id not in live:
            rows.append({**_job(job_id, old["title"], old["url"], [], old["department"], None), "change": "closed"})
    return rows


def apply(snapshot, rows):
    """Advance the snapshot by exactly the rows that were delivered."""
    result = dict(snapshot or {})
    for r in rows:
        if r["change"] == "closed":
            result.pop(r["jobId"], None)
        else:
            result[r["jobId"]] = {"fp": fingerprint(r), "title": r["title"], "url": r["url"], "department": r["department"]}
    return result


def summary(rows, first_run):
    count = Counter(r["change"] for r in rows)
    open_now = [r for r in rows if r["change"] != "closed"]
    before = None if first_run else count["unchanged"] + count["changed"] + count["closed"]
    known = {r["department"] for r in rows if r["change"] != "new"}
    new = [r for r in rows if r["change"] == "new"]
    return {
        "openJobs": len(open_now), "openJobsLastRun": before,
        "newJobs": None if first_run else count["new"], "closedJobs": None if first_run else count["closed"],
        "changedJobs": None if first_run else count["changed"],
        "growthPercent": round((len(open_now) - before) * 100 / before, 1) if before else None,
        "newJobsByDepartment": dict(Counter(r["department"] or "Unknown" for r in new).most_common()),
        "firstTimeDepartments": sorted({r["department"] for r in new if r["department"]} - known),
        "openJobsByDepartment": dict(Counter(r["department"] or "Unknown" for r in open_now).most_common(20)),
    }
