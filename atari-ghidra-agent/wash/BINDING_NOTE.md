# Binding note — atari-ghidra-agent v1.1.0

Subject under wash: this repository, exactly as delivered (25 files before the wash; version 1.1.0).
It is an operational client/server, not a learned model, so the SSC components are applied to the
*interface, state, evidence and failure behaviour* of the service rather than to a cognitive model.

## What the subject is

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Purpose | accept one explicitly submitted binary, analyse it with headless Ghidra, return a bounded report, and let an Atari 6502 client drive the same job over an Atari800 `H:` mailbox |
| Inputs | HTTP JSON (`{"path": …}`, `{"question": …}`) and the mailbox file `AGENT.REQ` (name + ATASCII EOL) |
| Outputs | job records, a hashed JSON report, a mailbox report rendered as ATASCII, `/v1/audit` |
| State it owns | `state/` — per-job directory, `audit.jsonl`, `audit.key`; nothing outside it is written |
| Side effects | Ghidra subprocess with a temporary project, deleted after analysis; no execution of the sample |
| Existing gates | bearer token, Host/Origin checks, size/queue/timeout caps, sealed OCTL dispatch unit (six predicates), HMAC receipt chain |
| What it does not establish | correctness or completeness of a decompilation, external validity, security of Ghidra against hostile input, real Atari hardware behaviour, or an external signature |

## Evidence boundary

`verify.py` can settle hashes, seals, container shape, version agreement and checklist counts without
running anything. Behavioural claims (a real decompilation, a mailbox round trip, refusal codes)
need the tests; the tests are shipped and their results are recorded in the README. Model output,
when the optional `--model` path is used, is unverified and is not an observation of runtime
behaviour.

## Wash binding

The wash is the SSC component set v3.0.1. Three components were selected for their proximity to this
subject's mechanism — SSC-113 Tool-Observation Interface, SSC-124 Cross-Module Messaging Protocol
and SSC-141 Uncertainty Self-Assessment — and three controls were taken from each. That is 9 of the
2,050 parent controls and 90 of the 20,500 source to-do items; the selection is deliberate and
stated, not a claim of total coverage.

Human-act controls (independent review, ownership assignment, institutional acceptance) remain
**BLOCKED** until a person other than the author acts. They are not closed by this wash.
