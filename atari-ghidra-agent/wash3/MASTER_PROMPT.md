# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash3 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute wash3's own prompts and workflows in the order fixed by
`wash3/WORKFLOW_SERIES.md`. Source requirement, required evidence and pass condition are
authoritative; never weaken them to fit the subject.

## The wash

`C:\Users\russe\OneDrive\Desktop\wash3` holds three collections — SCA (78 components, 12-15 items per control), SSC v3.0.0
(205 components, 10 tasks per control) and WFCC (60 products, 12 actions per control). EA-GAP09
selects 8 across all three: **141 controls,
1584 task rows**.

### Selected packages

| # | Package | Controls | Why |
|---|---|---|---|
| 1 | **SCA-53** SCA-53 Neural Semantic Parser | 18 | semantic parsing — the service parses a binary into a report |
| 2 | **SCA-58** SCA-58 Truth and Provenance Tracking System | 18 | truth and provenance tracking — receipts and digests |
| 3 | **SSC-112** SSC-112 Language Interface | 18 | language interface — the HTTP and mailbox surfaces |
| 4 | **SSC-113** SSC-113 Tool-Observation Interface | 18 | tool-observation interface — Ghidra output is the observation |
| 5 | **SSC-164** SSC-164 Prediction-Error Learning Engine | 18 | prediction-error learning — the gate refusal is the residual |
| 6 | **C26** C26 Request Router | 17 | request router — HTTP routing and method dispatch |
| 7 | **C44** C44 WFCC C44 | 17 | WFCC policy and audit product |
| 8 | **C48** C48 WFCC C48 | 17 | WFCC interface and telemetry product |

## Disposition rule

The phase or item title decides: a phase needing an independent party or an approval is
**BLOCKED**; a capacity phase with no measurement is **FAIL**; the rest are **PASS** against a
named artifact. The same rule is used for both subjects in the tailored package, with one
exception: the telemetry phase fails for UPS-006, which records nothing at runtime.

## Constraints

- Wash folder read-only. Dispositions PASS / FAIL / BLOCKED only.
- Never invent evidence, approvals or benchmark numbers.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash3/SERIES_LEDGER.csv`, `wash3/PACKAGE_*_BASELINE.txt`, `wash3/BINDING_NOTE.md`,
`wash3/WASH3_VERDICT.md`, `wash3/WASH3.json`, `wash3/TAILORED_*`.
