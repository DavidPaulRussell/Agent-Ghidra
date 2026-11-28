# TAILORED VERDICT — A and B (wash2)

**A: CONDITIONAL PASS** — 132 PASS, 24 FAIL,
24 BLOCKED.
**B: CONDITIONAL PASS** — 129 PASS, 27 FAIL,
24 BLOCKED.

## The difference that matters

**CTRL-077 immutable audit trail, telemetry phase: A passes, B fails.** A writes an HMAC-linked
receipt for every attempt and exposes an anchorable tip. B hashes 20,536 files at release and
answers `/source` from the manifest, but nothing at runtime records what was asked or refused.

A is weaker where B is strong: B's audit covers the whole mirror statically; A's covers only what
it did.

## Shared

Both fail the capacity phases (no load or soak measurement) and both leave acceptance phases
BLOCKED on an independent party.

## Human acts

1. For B, add runtime counters and a latency histogram so CTRL-077 can close.
2. For both, one capacity pass with measured numbers.
3. Bind RACI roles, commission independent review, sign the disposition.
