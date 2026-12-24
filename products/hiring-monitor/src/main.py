import asyncio
import hashlib

from apify import Actor

from .boards import BoardError, apply, compare, fetch_company, summary


DELAY = 1  # seconds between requests, as api.lever.co/robots.txt asks


async def main():
    async with Actor:
        options = await Actor.get_input() or {}
        companies = list(dict.fromkeys(str(c).strip() for c in options.get("companies") or [] if str(c).strip()))
        if not companies:
            await Actor.fail(status_message="Add at least one company, for example https://jobs.lever.co/palantir")
            return
        only_changes = options.get("onlyChanges", True)
        keep_text = options.get("includeDescriptions", False)
        store = await Actor.open_key_value_store(name="hiring-monitor-state")
        gate, checked, failed, seen = asyncio.Semaphore(1), 0, 0, set()

        async def load(company):
            async with gate:
                try:
                    return company, await asyncio.to_thread(fetch_company, company)
                except BoardError as err:
                    return company, err
                finally:
                    await asyncio.sleep(DELAY)

        # Work in small batches so a run that reaches its spending limit stops fetching.
        for start in range(0, len(companies), 10):
            for company, result in await asyncio.gather(*map(load, companies[start:start + 10])):
                if isinstance(result, BoardError):
                    failed += 1
                    await Actor.push_data({"recordType": "error", "input": company, "error": str(result)})
                    continue
                ats, slug, jobs = result
                if (ats, slug.lower()) in seen:
                    continue
                seen.add((ats, slug.lower()))
                key = "board-" + hashlib.sha256(f"{ats}/{slug.lower()}".encode()).hexdigest()[:40]
                snapshot = await store.get_value(key)
                rows = compare(jobs, snapshot)
                base = {"company": slug, "ats": ats.replace("lever-eu", "lever")}
                head = {"recordType": "summary", **base, "firstRun": snapshot is None, **summary(rows, snapshot is None)}
                charge = await Actor.push_data([head], charged_event_name="company-checked")
                if charge.charged_count < 1 and charge.event_charge_limit_reached:
                    await Actor.set_status_message("Stopped at your spending limit", is_terminal=True)
                    return
                checked += 1
                quiet = ("baseline", "unchanged") if only_changes else ()
                wanted = [r for r in rows if r["change"] not in quiet]
                # Baseline rows are remembered even when they are not requested; they are not billed.
                state = apply(snapshot, [r for r in rows if r["change"] in quiet])
                stop = charge.event_charge_limit_reached and not charge.chargeable_within_limit.get("job", 1)
                for i in range(0, len(wanted), 200):
                    part = wanted[i:i + 200]
                    items = [{"recordType": "job", **base, **{
                        k: v for k, v in r.items() if keep_text or k != "description"}} for r in part]
                    sent = await Actor.push_data(items, charged_event_name="job")
                    done = part[:sent.charged_count] if sent.event_charge_limit_reached else part
                    state = apply(state, done)
                    if len(done) < len(part):
                        stop = True
                        break
                    stop = sent.event_charge_limit_reached
                await store.set_value(key, state)
                if stop:
                    await Actor.set_status_message("Stopped at your spending limit", is_terminal=True)
                    return
        if not checked:
            await Actor.fail(status_message="No job board could be read. See the error rows in the dataset.")
            return
        await Actor.set_status_message(f"Checked {checked} companies, {failed} failed", is_terminal=True)
