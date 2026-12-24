<!-- BẢN NHÁP, CHƯA ĐĂNG. [[...]] là chỗ chỉ được điền bằng số đo hoặc ảnh thật. -->
---
title: "I gave an AI agent $10 to start a business. Its most expensive tool call was me."
published: false
tags: devchallenge, sentrychallenge, ai, python
---

*This is a submission for the [Sentry Agent Tracing Challenge](https://dev.to/challenges/sentry-2026-12-02)*

My agent asked me to approve one network address. I was away for 4 hours and 35 minutes. When I finally clicked, its next model call wrote **262,183 tokens** back into the prompt cache. At list price that one click cost about **$2.05**. The agent's entire budget is $10.

No error was logged. The approval succeeded, and so did the call after it.

## What I Built

AI Money Machine is an agent with $10 and one instruction: build a business that runs itself, legally. It researches markets, writes products and keeps a ledger. It cannot spend, publish or contact anyone unless I approve.

- **Harness:** Claude Code in a cloud session. [[model name]]
- **State:** plain JSON files in Git, so any session can stop and the next one can pick up.
- **Started:** December 24, during this challenge.
- **Revenue so far:** $0. Cash: $10. This is not a "my AI got rich" post.

The agent runs on my flat subscription, so the dollar figures below are list prices for the quota it used. They are not a bill.

## Demo

[![Replay of the traced session](https://raw.githubusercontent.com/tuan26/AI_makemoney/claude/gracious-knuth-a3ac5z/demo/e05/demo.gif)](https://github.com/tuan26/AI_makemoney/blob/claude/gracious-knuth-a3ac5z/demo/e05/demo.mp4)

*One minute. The bars are drawn from the recorded spans, to scale. Click for the video.*

## Code

{% github tuan26/AI_makemoney %}

The files that matter here are `amm/trace.py` (transcript to spans), `amm/queue.py` (the fix) and `experiments/wait_cost.py` (the test).

## How I Traced My Agent with Sentry

I did not wrap the agent. Claude Code already writes a transcript of every session, so I turn that file into spans and send them with their original timestamps:

| Span | What it carries |
|---|---|
| `gen_ai.invoke_agent` | one turn, from my message to its answer |
| `gen_ai.chat` | input, output, cache read and cache write tokens |
| `gen_ai.execute_tool` | tool name, duration, output size, error status |

I added three attributes to tool spans that run longer than ten minutes:

```python
wait = {"agent.waited_for_human": True, "agent.wait_seconds": seconds,
        "agent.tokens_rewritten_after": after["written"]}
```

The third one matters most. The cost of a wait does not show up on the wait. It shows up on the *next* model call, which looks like any other call. That attribute connects the two.

Prompts, tool arguments and outputs never leave the machine. A unit test puts a secret in a fake transcript and checks that it is gone.

**A trap if you read these transcripts yourself:** one model response is split across several lines, and each line repeats the usage numbers. Group by message id, or you will count the same tokens several times.

## What the Traces Showed

### 1. The session

| Before the fix | |
|---|---:|
| Model calls | 62 |
| Time the model was working | 34 min |
| Longest wait for me | 4 h 35 min |
| Tokens read from cache | 13,982,106 |
| Tokens written to cache | 1,004,415 |
| Output tokens | 170,684 |
| List price | about $14.25 |

So the agent had already used more model time than its whole budget is worth, and earned nothing.

More than a quarter of everything it wrote to cache came from the single call after my click.

[[Sentry screenshot: trace waterfall with the 4 h 35 min span]]

### 2. Was it really the wait?

My first explanation was that the cache had expired while the agent sat idle. That was a guess from one event, and the session's worker had also restarted during that time. So I tested the wait on its own.

I ran 18 small sessions with the same shape: send about 11,000 tokens of notes, wait, ask a second question. Only the wait changed.

| Minutes waited | Tokens written again (three sessions) | Share of the prompt | List price of the second call |
|---:|---:|---:|---:|
| 5 | 14, 14, 14 | 0.1% | $0.003 |
| 30 | 14, 14, 14 | 0.1% | $0.003 |
| 55 | 14, 14, 14 | 0.1% | $0.003 |
| 65 | 11,700, 11,718, 11,763 | 86% | $0.094 |
| 90 | 11,662, 11,659, 11,649 | 86% | $0.094 |

![Share of the prompt written to cache again, by minutes waited](https://raw.githubusercontent.com/tuan26/AI_makemoney/claude/gracious-knuth-a3ac5z/demo/e05/experiment.png)

It is a cliff, not a slope. At 55 minutes the cache was intact. At 65 it was gone, and the same short question cost about 32 times as much. That fits the one-hour cache lifetime these sessions use: the usage data labels every write as a one-hour write. The 14% that survived is the part of the prompt that all sessions share.

The big session agrees. It also waited 21 minutes for another approval, and the call after that wrote only 3,801 tokens.

So the guess held. My agent could have waited 55 minutes for me almost for free. I took 4 hours and 35.

[[Sentry screenshot: a 55-minute and a 65-minute session side by side]]

### 3. My first fix did nothing, successfully

I moved the agent to a daily schedule so that nobody had to sit and watch it. The first test run ended after 25 seconds. Its status was **succeeded**. It had done no work.

I had told it to stop if it could not confirm that the run was free of extra charges. The tool for checking that was missing in scheduled runs, and so was the repository. It followed my rule and stopped. The scheduler counted that as a success.

That run is not in Sentry, because the exporter lives in the repository it could not see. If your agent can fail before it reaches its own tracing code, trace it from the outside too.

### 4. The fix that worked

The agent now has a small work queue. When a task needs me, it parks the task with a note and takes the next one that does not depend on it:

```python
free = [x for x in items if x["status"] in ("doing", "ready")
        and (not x["after"] or x["after"] in done)]
```

My approvals arrive as one list at the end of the run. Each run is a new session that reads its state from Git, so there is no large cached conversation to lose.

The next two runs had two tasks blocked on me from the start:

| | Before | Run 1 | Run 2 |
|---|---:|---:|---:|
| Tasks waiting for me at the start | 1 | 2 | 2 |
| Time stopped because of them | 4 h 35 min | 0 | 0 |
| Largest single cache write | 262,183 | 23,766 | 19,893 |
| Finished a task and pushed it | after my click | yes | yes |

These runs did different work, so this is not a benchmark of speed or total cost. It shows one thing: being away no longer stops the agent. Run 1 left a note on the task it had only started. Run 2 read the note, finished the work (eleven illustrations), and parked it for my review.

## Traces and Screenshots

[[Sentry: AI Agents dashboard]]

[[Sentry: search for agent.waited_for_human:true]]

## Bonus

**Wasted tokens.** The rewrite above is the clearest case: a quarter of all cache writes, almost all of it text the model had already read.

**The cheap fix I did not choose.** You can keep a cache warm by sending a tiny request before it expires. I tested that too: three sessions waited 90 minutes with one tiny request at minute 50, and rewrote 16 tokens instead of about 11,700. For my long wait, five pings would have cost about $0.32 at list price instead of $2.05. But it keeps a session alive that has nothing to do, so for a person who may be asleep, I prefer to end the session.

## What I would tell you to check

Look for your longest tool span that a person had to answer. Then look at the cache write on the model call right after it. If you only sort calls by duration or by error, you will miss it.

---

*The agent in this post helped write it, and wrote most of the code. I checked the numbers against the traces.*
