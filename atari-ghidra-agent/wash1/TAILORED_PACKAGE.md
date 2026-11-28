# TAILORED PACKAGE — two Ghidra subjects, one control set

Tailored from wash1 bot **EA-GAP09 Edge Observability Agent**. Two subjects are run through the
same controls so their answers can be compared, not chosen between:

| tag | subject | what it is |
|---|---|---|
| **A** | `atari-ghidra-agent` 1.1.0 | live loopback Ghidra service + Atari 6502 client; analyses and receipts |
| **B** | `UPS-006` 1.5.0 | sealed OCTL charter gate, sandbox and 20,502-file mirror; describes and seals |

Both are Ghidra-adjacent, both use OCTL/1.0, both seal, both bind loopback. Neither is a
weightless chatbot, so the wash is applied at mechanism level and the fit is stated.

## Why these three packages

| package | mechanism | fits A | fits B |
|---|---|---|---|
| **WL052** Event-Driven Input Encoder | ordering of incoming events | mailbox and HTTP requests are ordered events | sandbox requests are events; `_run` is lazy |
| **WL065** Uncertainty Representation Layer | record ambiguity, do not hide it | timeout and truncation flags | `content_served: false`, declared vs verified |
| **WL089** Salience Estimator | what deserves processing | refusal-code priority, gate order | 405/411/413/415/431/400/403 ordered boundaries |

## Why these six controls

C001 charter, C005 decision rights, C009 traceability, C013 typed outputs, C051 threat model,
C092 interface specification: the six both subjects can answer from real artifacts.

## The twelve steps

The wash's legend, unchanged. Each step is dispositioned per subject:

01. Decompose the control into atomic requirements
02. Establish the technical baseline
03. Specify interfaces and state transitions
04. Design the implementation change
05. Implement behind a controlled integration boundary
06. Instrument measurable evidence
07. Verify normal and boundary behavior
08. Exercise failure and adversarial modes
09. Apply security and integrity controls
10. Validate performance and capacity
11. Complete documentation, provenance, and operationalization
12. Conduct institutional acceptance and closeout

Dispositions are fixed in `wash1/build_tailor.py` and reproduced in `TAILORED_LEDGER.csv`:
**216 control-tasks, 432 rows**, one per subject.

## Constraints

- Subject B is a checksum-sealed release: **read-only**, referenced by absolute path, hashed in place.
- The wash folder is read-only. Dispositions PASS / FAIL / BLOCKED only; nothing upgraded past the
  wash's shipped policy that independent review is NOT_PERFORMED.
- A PASS means an artifact exists and was checked, never that a reviewer accepted it.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash1/TAILORED_LEDGER.csv`, this package, `wash1/TAILORED_VERDICT.md`.
