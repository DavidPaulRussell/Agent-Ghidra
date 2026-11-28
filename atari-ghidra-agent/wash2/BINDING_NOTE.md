# Binding note — atari-ghidra-agent v1.1.0 under wash2 / EA-GAP09

Subject: this repository at version 1.1.0. Bound bot: **EA-GAP09 Edge Observability Agent**
("correlate scoped signals and expose missing or stale telemetry as unknown").

## Subject contract

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Inputs | HTTP JSON; mailbox `AGENT.REQ`; one sample file |
| Outputs | job records, hashed report, ATASCII mailbox report, `/v1/audit` |
| Owned state | `state/` — per-job directory, `audit.jsonl`, `audit.key` |
| Side effects | Ghidra subprocess on a temporary project; sample never executed |
| Gates | bearer token, Host/Origin checks, five ceilings, sealed OCTL unit (six predicates), HMAC chain |
| Not established | decompilation correctness, external validity, Ghidra safety on hostile input, real hardware, external signature |

## Why wash2 fits at mechanism level

wash2's candidates are cognitive-architecture components (invariant detection, policy evaluation,
novelty, uncertainty, experience, consolidation). The subject is infrastructure, so each package
binds to a mechanism the service actually has:

| package | mechanism in the subject |
|---|---|
| SSC-041 Invariant Relationship Detector | sealed gate, audit link and report schema must hold or fail loudly |
| SSC-068 Policy Evaluator | dispatch is a policy over six host-derived facts |
| SSC-080 Novelty Detector | malformed or unseen input is the normal case |
| SSC-081 Uncertainty Estimator | timeout, truncation and model caveats |
| SSC-095 Experience Store | job records and receipts |
| SSC-096 Memory Consolidation | the audit chain condensing events into a head |

## Evidence boundary

Each control carries the wash's ten phases. The phase title decides the disposition and the
artifact: acceptance and independent phases are BLOCKED; capacity phases are FAIL because nothing
is measured under load; the rest are PASS against a named file. The wash's own packages report the
same closure state — 1,000 tasks dispositioned, **0 closed**, blocked on phase 9 (independent
review) and phase 10 (authority). This record does not upgrade that.

## Human acts outstanding

RACI binding, independent review, authority disposition, and the capacity pass. They are named in
`wash2/WASH2_VERDICT.md`.
