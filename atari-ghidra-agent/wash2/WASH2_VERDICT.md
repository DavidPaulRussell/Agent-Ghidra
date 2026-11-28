# WASH2 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**Disposition: CONDITIONAL PASS.** 108 controls, 1,080 task rows: 840 PASS,
96 FAIL, 144 BLOCKED. No control closes while it holds a FAIL or an
open BLOCKED row.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash2 — 105 SSC candidates, 100 controls / 1,000 tasks each |
| Bot bound | EA-GAP09 Edge Observability Agent |
| Selected | 6 packages, 108 controls, 1,080 tasks (1.03% of 105,000) |

## What fails, and why it is the same failure

Capacity phases (latency budget, throughput capacity, cost governance, load/stress/soak) FAIL
across the packages: the subject measures nothing under load. Collapsing the repeats, the gap is
one: **no capacity pass**.

## What is blocked

Phase 9/10 acceptance rows and every `Independent review`, `signoff`, `Disposition`, `Baseline
freeze` and `Acceptance` phase: they need a party other than the author. The wash's own packages
report the same: closure 0, 1,000 tasks dispositioned but none closed.

## Human acts requested

1. Run the six package baselines on extracted copies and compare with the shipped status quoted here.
2. Add a capacity pass with measured throughput, latency distribution and degradation behaviour.
3. Bind the RACI roles, commission the independent review, sign the disposition.

## Interpretation boundary

Engineering conformance to selected controls of a cognitive-architecture wash, applied at
mechanism level to an infrastructure agent. No sentience, external-validity or fitness claim.
