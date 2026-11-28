# WASH1 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**Disposition: CONDITIONAL PASS.** All 108 selected controls are recorded; 1080 tasks pass,
108 fail on one repeated gap, and 108 are blocked on human acts.
No control is closed while it holds a FAIL or an open BLOCKED row.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash1 — 120 WL packages, 100 controls and 1,200 tasks each |
| Bot bound | EA-GAP09 Edge Observability Agent |
| Selected | 6 packages, 108 controls, 1,296 tasks (1.3% of 120,000) |
| Dispositions | 1080 PASS, 108 FAIL, 108 BLOCKED |

## Failures

The same step fails in every control, so it is one gap, not 108:

- **Step 10, performance and capacity** — no load, soak or capacity measurement exists.

## Blocked

Step 12 (institutional acceptance) in every control, plus the wash-named
human acts:

- C003 named owners
- C010 exit-criteria approval
- C050 adaptation-policy approval
- C060 independent security review
- C099 institutional sign-off

## Human acts requested

1. Add a capacity pass: representative workload, load and soak, degradation behaviour, measured numbers.
2. Name the owners; approve exit criteria and the adaptation policy.
3. Commission the independent security review and institutional sign-off.
4. Reproduce each package baseline on an extracted copy so the shipped summary is compared, not quoted.

## Rerun triggers

- Any change to host.py, the gate, the report schema, the audit format or the Atari client.
- A failing verify.py or test module.
- Completion of a human act above, or of the capacity pass.

## Interpretation boundary

Engineering conformance to selected controls of a weightless-chatbot wash, applied at
mechanism level to an infrastructure agent. No sentience, external-validity, security-
certification or fitness claim is made.
