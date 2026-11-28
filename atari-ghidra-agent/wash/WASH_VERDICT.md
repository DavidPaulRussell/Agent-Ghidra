# WASH VERDICT — atari-ghidra-agent v1.1.0

**Disposition: CONDITIONAL PASS.** Every selected control has a task record; 69 tasks pass
with an artifact, 4 fail on a named gap, and 17 are blocked on human acts that this wash
cannot perform. No control is closed while it contains a FAIL or an open BLOCKED item.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | SSC v3.0.1 (205 components, 20,500 controls, 205,000 tasks) |
| Selected | 3 components, 9 controls, 90 tasks |
| Coverage | 9 / 2,050 controls (0.44%), 90 / 20,500 tasks (0.44%) |
| Dispositions | 69 PASS, 4 FAIL, 17 BLOCKED |

## Failures (gaps in the subject)

- `SSC-113-CTRL-058-TASK-08` — No incident-response runbook or escalation owner is recorded (README.md)
- `SSC-141-CTRL-015-TASK-06` — No test forces the truncation path or the analysis-timeout path (wash/BINDING_NOTE.md)
- `SSC-141-CTRL-015-TASK-08` — No corruption test targets the uncertainty metadata itself (wash/BINDING_NOTE.md)
- `SSC-141-CTRL-052-TASK-08` — No incident-response integration or on-call owner (README.md)

## Blocked (human acts)

- `SSC-113-CTRL-021-TASK-08` — No independent security reviewer; the authorization matrix is described, not signed
- `SSC-113-CTRL-021-TASK-10` — Acceptance sign-off belongs to an institutional authority; none has acted
- `SSC-113-CTRL-022-TASK-08` — Output review is self-review; no second reviewer has examined field semantics
- `SSC-113-CTRL-022-TASK-10` — Formal output acceptance awaits the institutional reviewer
- `SSC-113-CTRL-058-TASK-09` — No independent security review has been performed
- `SSC-113-CTRL-058-TASK-10` — Release safety gate needs a named authority
- `SSC-124-CTRL-017-TASK-10` — Baseline freeze requires a technical sign-off independent of the author
- `SSC-124-CTRL-027-TASK-08` — No independent authorization review or signed matrix
- `SSC-124-CTRL-027-TASK-10` — Acceptance of the authority model is an institutional act
- `SSC-124-CTRL-030-TASK-08` — No independent reviewer has executed the suite
- `SSC-124-CTRL-030-TASK-10` — Conformance acceptance is not signed
- `SSC-141-CTRL-015-TASK-10` — Technical sign-off on the uncertainty vocabulary is pending
- `SSC-141-CTRL-052-TASK-09` — Independent safety review not performed
- `SSC-141-CTRL-052-TASK-10` — Release safety gate not signed
- `SSC-141-CTRL-007-TASK-02` — No RACI or named accountable owner is recorded
- `SSC-141-CTRL-007-TASK-09` — Independent review and remediation cycle not run
- `SSC-141-CTRL-007-TASK-10` — Closure and release disposition need institutional authority

## Human acts requested

1. Name an accountable owner and sign the RACI for this repository (SSC-141-CTRL-007-TASK-02).
2. Perform one independent review of interfaces, security and uncertainty claims
   (TASK-08/09 rows) and record the reviewer's name, date and findings.
3. Sign the acceptance and release dispositions that are currently BLOCKED.
4. Own an incident-response runbook so SSC-113-CTRL-058-TASK-08 and SSC-141-CTRL-052-TASK-08
   can close.

## Rerun triggers

- Any change to `host.py`, the sealed gate, the report schema, the audit format or the Atari client.
- A failing `verify.py` or any test module.
- A human act above being performed: close the affected rows and re-issue this verdict.

## Interpretation boundary

This is engineering conformance to selected SSC controls. It is not a claim of sentience,
external validity, security certification or fitness for purpose. PASS means an artifact
exists and was checked; it does not mean an independent party has accepted it.
