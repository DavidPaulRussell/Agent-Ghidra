# WASH5 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**CONDITIONAL PASS.** 2700 task rows: 2082 PASS, 246 FAIL,
372 BLOCKED.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash5 — 210 SLLM/SCB components, 2,500 tasks each |
| Bot | EA-GAP09 Edge Observability Agent |
| Selected | 6 packages, 108 controls, 2700 tasks (4.5% of 60,000) |

## Failures

Capacity, throughput, latency and benchmark tasks fail: the subject measures nothing under load.
Collapsed, the gap is one — no capacity pass.

## Blocked

Tasks whose text requires a human owner, independent review or approval. The packages' own
`task_status.csv` marks 600 of 2,500 as PENDING_HUMAN_GOVERNANCE; this record keeps that class
blocked for the subset it selects rather than upgrading it.

## Human acts requested

1. Run the six package baselines and compare with their `task_status.csv`.
2. Add a capacity pass with measured numbers.
3. Bind owners, commission independent review, sign the approval gates.

## Interpretation boundary

Engineering conformance to selected SLLM controls, applied at mechanism level. No sentience,
external-validity or fitness claim.
