# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash2 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute the wash's own prompts and workflows in the order fixed by
`wash2/WORKFLOW_SERIES.md`; the parent requirement, acceptance evidence and gate text stay
authoritative and are never weakened to fit the subject.

## Objective

An auditable record that each selected control was executed against the subject, every task
dispositioned against the wash's gate, and a subject-level verdict.

**Bot purpose:** correlate scoped signals and expose missing or stale telemetry as unknown.
**Seam:** signal stream → scoped trace and health-evidence report.

## The subject

A loopback Ghidra service plus an Atari 6502 client. It snapshots one submitted file, gates
dispatch through a sealed OCTL unit, receipts every attempt into an HMAC chain, and returns a
bounded hashed report. It is infrastructure, not a cognitive model: the binding is mechanism-level.

## The wash

`C:\Users\russe\OneDrive\Desktop\wash2` — 105 SSC implementation candidates, 100 controls and 1,000 tasks each, with the
source prompt/workflow file vendored under `source/` and a shared `ssc_core` chassis. This
application takes the 6 packages and 18 controls EA-GAP09 selects: **108 controls, 1,080 tasks**.

### Selected packages

| # | Package | Controls | Why it applies |
|---|---|---|---|
| 1 | **SSC-041** SSC-041 Invariant Relationship Detector | 18 | Invariant relationship detection — the sealed gate, the audit link and the report schema are invariants that must hold or fail loudly. |
| 2 | **SSC-068** SSC-068 Policy Evaluator | 18 | Policy evaluation — the dispatch gate is a policy over six host-derived facts. |
| 3 | **SSC-080** SSC-080 Novelty Detector | 18 | Novelty detection — an unseen or malformed input is the normal case; the service must not treat it as known. |
| 4 | **SSC-081** SSC-081 Uncertainty Estimator | 18 | Uncertainty estimation — truncation, timeout and model-output caveats are the uncertainty surface. |
| 5 | **SSC-095** SSC-095 Experience Store | 18 | Experience store — job records and receipts are the accumulated experience. |
| 6 | **SSC-096** SSC-096 Memory Consolidation Engine | 18 | Memory consolidation — the audit chain condenses events into a verifiable head. |

Each control carries the wash's ten phase tasks. The phase title decides the disposition: a phase
that needs an independent party or an authority is BLOCKED; a capacity phase with no measurement is
FAIL; the rest are PASS against a named artifact.

## Constraints

- Dispositions PASS / FAIL / BLOCKED only; no task is upgraded past the wash's shipped policy
  (independent review NOT_PERFORMED, closure blocked).
- The wash folder is read-only. Nothing inside it is modified.
- Never invent evidence, approvals or benchmark numbers; missing material is BLOCKED and named.
- Human acts (RACI roles, independent review, authority disposition) stay BLOCKED.

## Steps

1. Read `wash2/BINDING_NOTE.md`.
2. For each package, record the SHA-256 and the shipped status quoted in the series; run the
   baseline (`python run.py --verify`, `python -m unittest discover -s tests -t .`) on an extracted
   copy when the package is available.
3. Read each control's requirement, required evidence and pass condition in the vendored source.
4. Execute phases 1–10 per control against the subject's artifacts.
5. Record one ledger row per task; re-run `verify.py` and the tests after each package.
6. Emit `wash2/WASH2_VERDICT.md`; keep the engineering-conformance boundary.

## Outputs

`wash2/SERIES_LEDGER.csv`, `wash2/PACKAGE_*_BASELINE.txt`, `wash2/BINDING_NOTE.md`,
`wash2/WASH2_VERDICT.md`, `wash2/WASH2.json`, `wash2/TAILORED_*` for the two-subject package.
