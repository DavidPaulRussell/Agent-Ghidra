# TAILORED VERDICT — A and B (wash3)

**A: CONDITIONAL PASS** — 170 PASS, 0 FAIL, 34 BLOCKED.
**B: CONDITIONAL PASS** — 164 PASS, 6 FAIL, 34 BLOCKED.

Both carry the same control set and the same 34 blocked acceptance rows. They diverge in exactly
six rows: phase T08 of C26's six controls, "Instrument observability and evidence-grade audit
telemetry" — A writes an HMAC receipt per attempt, B writes nothing at runtime and answers from a
release manifest. No capacity phase falls inside the six selected controls, so the capacity gap is
recorded only in the full wash3 ledger.
