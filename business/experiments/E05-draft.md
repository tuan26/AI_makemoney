<!-- NHÁP. Chưa đăng. Các chỗ [TODO] chỉ được điền bằng số đo thật. -->

# My agent has $10 and one job: make money. Its most expensive step was waiting for me.

*This is a submission for the [Sentry Agent Tracing Challenge](https://dev.to/challenges/sentry-2026-12-02)*

## What I Built

I gave an AI agent a $10 budget and a goal: build a business that runs itself. It researches markets, builds small products and keeps a ledger. It cannot spend, publish or message anyone without my approval.

It runs on Claude Code in a cloud session. State lives in Git, so each session can stop at any point and the next one carries on. [TODO: model shown in the trace]

Revenue so far: $0. This post is about what the traces showed, not about getting rich.

## Demo

[TODO: video]

## How I Traced My Agent with Sentry

Claude Code already writes a transcript of every session. I did not want to wrap the agent, so I replay the transcript into Sentry with the original timestamps:

- one `gen_ai.invoke_agent` span per turn
- one `gen_ai.chat` span per model call, with fresh, cached, cache-write and output tokens
- one `gen_ai.execute_tool` span per tool call, marked as an error when the tool failed

The parser keeps only names, times, sizes and token counts. Prompts, results and tool arguments never leave the machine, and a test checks that.

One detail cost me a wrong number: the transcript splits a single model response across several lines. Count lines and you count tokens several times. Group by message id.

## What the Traces Showed

**How it performs.** Numbers from the build session: [TODO: final figures from state/traces].

**What went wrong.** I expected the waste to be in web research. It was not.

The agent asked me to approve a network change, and I was away. That one tool call took 4 hours 35 minutes. The model did nothing in that time, so it looked free.

Then I clicked approve. The next model call wrote **262,183 tokens** to the prompt cache, the largest write of the session. The calls just before it wrote fewer than 10,000 each. The likely reason is that the cached context had expired while the agent sat waiting, so the whole conversation had to be loaded again.

In a log this is invisible: the approval succeeded, and the next step succeeded. In the waterfall it is one very long bar followed by one very large number.

**How I fixed it.** Scheduled runs may no longer block on a human:

1. Anything that needs approval goes into a file, and the agent moves on to other work.
2. Each run starts as a new session that reads state from Git, instead of resuming a long one.
3. Every run saves its own trace summary, so the next run can see what the last one cost.

[TODO: before and after table from the first scheduled runs]

## Traces and Screenshots

[TODO]

## Bonus

[TODO: wasted tokens and failed tool calls, only what the traces confirm]

---

*The agent in this post also helped draft it. I checked the numbers against the traces.*
