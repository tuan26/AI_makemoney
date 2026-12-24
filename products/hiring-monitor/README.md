# Lever Hiring Monitor

Know when a company starts hiring, stops hiring, or opens its first role in a new team.

Give it a list of companies that use **Lever** for their careers page. Run it on a schedule. Each run compares the live job board with your previous run and returns:

- **One summary per company:** open roles now and last time, growth, new roles by department, and departments that appear for the first time.
- **One row per job** that is new, changed (title, location, department or salary) or closed.

## Who uses it

- **Sales teams:** reach out when an account opens its first security or data role.
- **Recruiters:** see new roles at target companies the day they appear.
- **Investors and analysts:** follow hiring growth across a portfolio or a sector.
- **Job seekers:** watch a short list of companies.

## Input

```json
{"companies": ["https://jobs.lever.co/acme", "acme"], "onlyChanges": true}
```

A bare name tries the global Lever site first, then the EU one.

**First run:** with `onlyChanges` on, the first run records a baseline and returns summaries only. Changes appear from the second run. Turn it off to get every open job each time.

## Output

```json
{"recordType": "summary", "company": "acme", "ats": "lever", "firstRun": false, "openJobs": 42,
 "openJobsLastRun": 38, "newJobs": 6, "closedJobs": 2, "changedJobs": 1, "growthPercent": 10.5,
 "newJobsByDepartment": {"Security": 2, "Sales": 4}, "firstTimeDepartments": ["Security"]}
```

```json
{"recordType": "job", "change": "new", "company": "acme", "title": "Security Engineer", "department": "Security",
 "locations": ["Berlin"], "salary": null, "postedAt": "2026-12-20T09:00:00Z", "url": "https://..."}
```

## Pricing

You pay per company checked and per job returned. No subscription, and unchanged jobs are free when `onlyChanges` is on.

| What you do | Events | Cost |
|---|---|---:|
| Check 20 companies once, 15 changes | 20 companies + 15 jobs | $0.145 |
| Check 100 companies daily for a month, 600 changes | 3,000 companies + 600 jobs | $16.80 |

A small Apify start fee may apply to each run. Companies that cannot be read are not charged. If a run reaches your spending limit, jobs that were not delivered are returned by the next run.

## Run it every morning

1. Save your company list as a task.
2. Add a schedule, for example `0 7 * * *`.
3. Connect the dataset to Slack, Google Sheets or a webhook with an Apify integration.

To see only strong signals, filter summaries where `firstTimeDepartments` is not empty or `growthPercent` is above 20.

## Questions

**How do I find a company's board name?** Open its careers page and click a job. If the address is `jobs.lever.co/acme/...`, the name is `acme`.

**Why are there no jobs in my first run?** The first run records a baseline. Set `onlyChanges` to `false` to get all open jobs now.

**Can I use it from an AI agent?** Yes, through the Apify API or MCP server. It needs only limited permissions.

## Good to know

- Data comes from the public postings feed that Lever documents for this purpose, one request per second. No login, no applicant or recruiter data.
- Other providers (Greenhouse, Ashby, Workday and so on) are not supported.
- `closed` means the job is no longer on the public board. It may have been filled, paused or hidden.
- Salary is returned only when the employer publishes it in a structured field.
- A board that fails to load is reported as an error. Its jobs are never marked as closed because of it.
- History is kept in your own Apify account, in the key-value store `hiring-monitor-state`.
