# Company Hiring Monitor

Know when a company starts hiring, stops hiring, or opens its first role in a new team.

Give it a list of companies that use **Greenhouse, Lever or Ashby**. Run it on a schedule. Each run compares the live job board with your previous run and returns:

- **One summary per company:** open roles now and last time, growth, new roles by department, and departments that appear for the first time.
- **One row per job** that is new, changed (title, location, department or salary) or closed.

## Who uses it

- **Sales teams:** reach out when an account opens its first security or data role.
- **Recruiters:** see new roles at target companies the day they appear.
- **Investors and analysts:** follow hiring growth across a portfolio or a sector.
- **Job seekers:** watch a short list of companies.

## Input

```json
{"companies": ["https://jobs.lever.co/acme", "greenhouse:acme", "acme"], "onlyChanges": true}
```

A bare name tries each provider in turn. Use a URL or `provider:name` when you want to be certain.

**First run:** with `onlyChanges` on, the first run records a baseline and returns summaries only. Changes appear from the second run. Turn it off to get every open job each time.

## Output

```json
{"recordType": "summary", "company": "acme", "ats": "greenhouse", "firstRun": false, "openJobs": 42,
 "openJobsLastRun": 38, "newJobs": 6, "closedJobs": 2, "changedJobs": 1, "growthPercent": 10.5,
 "newJobsByDepartment": {"Security": 2, "Sales": 4}, "firstTimeDepartments": ["Security"]}
```

```json
{"recordType": "job", "change": "new", "company": "acme", "title": "Security Engineer", "department": "Security",
 "locations": ["Berlin"], "salary": null, "postedAt": "2026-12-20T09:00:00Z", "url": "https://..."}
```

## Pricing

You pay per company checked and per job returned. Companies that cannot be read are not charged. If a run reaches your spending limit, jobs that were not delivered are returned by the next run.

## Good to know

- Data comes from the public job board feeds that these providers offer. No login, no applicant or recruiter data.
- Other providers (Workday, SmartRecruiters and so on) are not supported yet.
- `closed` means the job is no longer on the public board. It may have been filled, paused or hidden.
- Salary is returned only when the employer publishes it in a structured field. Greenhouse salaries usually appear only in the description.
- A board that fails to load is reported as an error. Its jobs are never marked as closed because of it.
- History is kept in your own Apify account, in the key-value store `hiring-monitor-state`.
