# Bad Caller (library)

Difficult callers for testing AI phone agents, and a scorer that uses fixed rules on the transcript.

- `callers.json`: 12 callers, each with instructions for the calling agent and the rules its call must meet.
- `score.py`: `score(caller, turns)` returns pass, fail or invalid with quoted evidence; `compare(before, after)` shows whether a prompt change helped.

Written before the Callin.io Hackathon. It will be declared there as pre-existing code. The part that places calls is not written yet.

Limits: rules read the transcript, so they miss tone, delay and interruptions. Rules are English only.
