# Binding note — atari-ghidra-agent v1.1.0 under wash5 / EA-GAP09

Bound bot: **EA-GAP09 Edge Observability Agent**. wash5 supplies 210 runnable component zips
(SCB chassis and SLLM v2.0.0); EA-GAP09 selects six SLLM components covering prediction, belief
state, belief update, reasoning-state tracking, reasoning trace and feedback.

## Subject contract

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Inputs | HTTP JSON; mailbox `AGENT.REQ`; one sample file |
| Outputs | job records, hashed report, ATASCII mailbox report, `/v1/audit` |
| Owned state | `state/` — per-job directory, `audit.jsonl`, `audit.key` |
| Gates | bearer token, Host/Origin checks, five ceilings, sealed OCTL unit, HMAC chain |

## Evidence boundary

Each package ships `evidence/task_status.csv` with 2,500 tasks and its own status
(AUTOMATED_COMPLETE / PENDING_HUMAN_GOVERNANCE). That status is about the package's component, not
about this subject, so it is recorded but not copied: the task text decides the disposition.
A task needing a human act is BLOCKED; capacity/benchmark tasks are FAIL because the subject has no
capacity measurement; the rest PASS against a named artifact.

## Finding

In the tailored subset the two subjects do **not** diverge: none of the eighteen selected control
tasks across the three packages asks for runtime telemetry instrumentation. The capacity and
human-act gaps are identical. The telemetry difference found in wash1–wash3 is therefore
control-dependent, not a general property of the pair.

## Human acts outstanding

Package owners, independent review, approval gates, and a capacity pass — named in
`wash5/WASH5_VERDICT.md`.
