# Binding note — atari-ghidra-agent v1.1.0 under wash3 / EA-GAP09

Bound bot: **EA-GAP09 Edge Observability Agent** ("correlate scoped signals and expose missing or
stale telemetry as unknown"). wash3 mixes three collections, and EA-GAP09 draws on all three:
SCA components, SSC v3.0.0 components and WFCC products.

## Subject contract

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Inputs | HTTP JSON; mailbox `AGENT.REQ`; one sample file |
| Outputs | job records, hashed report, ATASCII mailbox report, `/v1/audit` |
| Owned state | `state/` — per-job directory, `audit.jsonl`, `audit.key` |
| Side effects | Ghidra subprocess on a temporary project; sample never executed |
| Gates | bearer token, Host/Origin checks, five ceilings, sealed OCTL unit, HMAC chain |

## Collection fit

| collection | tasks per control | how it binds |
|---|---|---|
| SCA (78) | 12–15 items | semantic parsing, truth/provenance: report and receipt semantics |
| SSC (205) | 10 phases by domain | observation, language interface, prediction error = gate refusal |
| WFCC (60) | 12 actions | router, policy and audit products = HTTP routing, gate, receipts |

## Evidence boundary

The phase title decides the disposition: independent/approval/acceptance phases are BLOCKED;
capacity phases FAIL where nothing is measured; the rest PASS against a named artifact. The wash
itself states closure is 0 for its candidates; this record does not upgrade that.

## Human acts outstanding

RACI binding, independent review, authority disposition, and a capacity pass — named in
`wash3/WASH3_VERDICT.md`.
