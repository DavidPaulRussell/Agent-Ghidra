# TAILORED VERDICT — A and B

**A: CONDITIONAL PASS** — 180 PASS, 18 FAIL,
18 BLOCKED.
**B: CONDITIONAL PASS** — 162 PASS, 36 FAIL,
18 BLOCKED.

Six controls x three packages x twelve steps x two subjects = 432 rows in `TAILORED_LEDGER.csv`.

## Where the two subjects differ

**Step 6, instrumentation — A passes, B fails.** A appends every attempt to an HMAC receipt chain
with a tamper-evident tip. B records one `LIVE.json` probe at release time and has no runtime
telemetry: its sandbox logs are suppressed (`log_message` returns) and nothing counters requests,
refusals or latency. That is the single real quality difference this package surfaces.

Where it is close: B is stronger on static integrity (20,536 hashed files, 34 offline checks, a
chain of custody from the source mirror), A is stronger on runtime evidence.

## Shared failures

**Step 10, performance and capacity** fails for both. B has caps (32 sockets, 4 calls, 10 s/60 s)
but no load or soak run; A has a queue cap and a worker but no measured throughput.

## Shared blockers

**Step 12, institutional acceptance**, in all 18 control-tasks per subject — plus, for A, the wash-named human
acts C003 owners, C010 exit criteria, C050 adaptation policy, C060 security review, C099 sign-off.

## Human acts requested

1. For B: add request counters and a latency histogram so step 6 can pass.
2. For both: one capacity pass with a representative workload and the measured numbers.
3. Name owners, approve exit criteria, commission the independent review, sign the disposition.

## Interpretation boundary

Engineering conformance to six selected controls of a chatbot wash, applied at mechanism level.
Not a comparison of fitness for purpose, and not a sentience, security-certification or
external-validity claim.
