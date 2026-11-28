# Binding note — atari-ghidra-agent v1.1.0 under EA-GAP09

Subject under wash: this repository at version 1.1.0. The bound bot is **EA-GAP09 Edge
Observability Agent** — "correlate scoped signals and expose missing or stale telemetry as
unknown" — chosen because the subject's whole visible surface is telemetry: job states, refusals,
receipts and coverage flags.

## What the subject is

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Purpose | accept one submitted binary, analyse it with headless Ghidra, return a bounded report; an Atari 6502 client can drive the same job over an Atari800 `H:` mailbox |
| Inputs | HTTP JSON and the mailbox `AGENT.REQ`; the sample file itself |
| Outputs | job records, hashed JSON report, ATASCII mailbox report, `/v1/audit` |
| State it owns | `state/` — per-job directory, `audit.jsonl`, `audit.key` |
| Side effects | Ghidra subprocess on a temporary project; the sample is never executed |
| Gates already enforced | bearer token, Host/Origin checks, five size/queue/timeout ceilings, sealed OCTL unit with six predicates, HMAC receipt chain |
| Not established | decompilation correctness or completeness, external validity, Ghidra's own safety on hostile input, real Atari hardware, an external signature |

## Where the fit is partial, and why that is recorded

The wash targets a weightless, no-LLM chatbot substrate. The subject is infrastructure. The
binding is therefore mechanism-level: signal ingestion (WL052), state revision on evidence
(WL064), ambiguity that must not be hidden (WL065), arbitration between work and the outside
world (WL088 — where the 1.0.0 client could not hear BREAK), and what deserves processing first
(WL089). WL051's transient state maps to queue and job state, not to a reservoir.

**Deployment constraint:** satisfied by construction and *declared*, not measured — no model sits
on the request path. `--model` is opt-in and calls a separate Ollama server.

## Evidence boundary

Step outcomes are decided by the step, not per control, because the wash's twelve steps are one
legend applied to all 108 controls. Each row still names the control and task it belongs to, so a
control-level disagreement can be raised against a specific row. Acceptance (step 12) stays
BLOCKED throughout: reviewers own it.

## Human acts outstanding (wash-named)

- C003 named owners
- C010 exit-criteria approval
- C050 adaptation-policy approval
- C060 independent security review
- C099 institutional sign-off
