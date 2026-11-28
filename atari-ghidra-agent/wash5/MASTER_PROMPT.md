# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash5 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute wash5's own prompts and workflows in the order fixed by
`wash5/WORKFLOW_SERIES.md`; the source requirement, evidence and pass condition stay authoritative.

## The wash

`C:\Users\russe\OneDrive\Desktop\wash5` holds 210 runnable component zips (SCB chassis and SLLM v2.0.0). Each SLLM package
carries `evidence/task_status.csv` with 2,500 tasks and the package's own status. EA-GAP09 selects
6 packages x 18 controls x 25 tasks = **2,700 rows**.

### Selected packages

| # | Package | Controls | Tasks | Why |
|---|---|---|---|---|
| 1 | **SLLM-007** SLLM-007 Generative Prediction Engine | 18 | 450 | generative prediction — the report is a prediction over a binary |
| 2 | **SLLM-019** SLLM-019 Belief-State Manager | 18 | 450 | belief-state management — job state is the belief |
| 3 | **SLLM-020** SLLM-020 Bayesian Belief Updater | 18 | 450 | bayesian belief update — state moves only on observed evidence |
| 4 | **SLLM-037** SLLM-037 Intermediate Reasoning-State Tracker | 18 | 450 | intermediate reasoning-state tracking — per-job progress |
| 5 | **SLLM-039** SLLM-039 Sequential Reasoning Trace | 18 | 450 | sequential reasoning trace — the audit chain is the trace |
| 6 | **SLLM-058** SLLM-058 Top-Down Feedback Channel | 18 | 450 | top-down feedback — refusals and failures feed back into the caller |

## Disposition rule

The package's status is **not** used as the subject's status: its automated evidence is about its
own component. Each task's text decides instead — a human act is BLOCKED, a capacity or benchmark
measurement we do not have is FAIL, the rest PASS against a named artifact. For UPS-006 the
telemetry/audit tasks FAIL, because it records nothing at runtime.

## Constraints

- Wash folder read-only; packages read from their zips, not extracted or modified.
- Dispositions PASS / FAIL / BLOCKED only; no invented evidence or approvals.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash5/SERIES_LEDGER.csv`, `wash5/PACKAGE_*_BASELINE.txt`, `wash5/BINDING_NOTE.md`,
`wash5/WASH5_VERDICT.md`, `wash5/WASH5.json`, `wash5/TAILORED_*`.
