# Atari / OCTL Ghidra bridge

A **slim live client**: the Atari program submits a Ghidra analysis job itself, waits, and displays
the result. It talks to the host through an Atari800 `H:` mailbox directory; there is no manual
report copying step.

```
Atari 6502 client (E: console, H1: mailbox)
   H1:AGENT.REQ  -> host.py mailbox bridge
                      -> sealed OCTL/1.0 dispatch gate (OVM/1, in-process)
                      -> queue -> analyzeHeadless + AgentReport.java
   H1:AGENT.RPT  <- bridge renders bounded ATASCII
   H1:AGENT.RDY  <- publication marker (written last)
```

The submitted binary is analyzed, not executed. Ghidra and its JVM stay on the host: no 6502
hardware or emulator can run Ghidra itself, so the Atari side is a client, not a Ghidra port.

## Two different OBX formats

* `atari/GHIDRA.OBX` is the Atari DOS 2 binary-load executable (MADS 2.1.9, RUNAD `$2000`). It is
  the client. It does not contain Ghidra and needs the host bridge.
* `octl/gate.obx1` is **OCTL OBX1**, an unrelated image format whose magic is `OBX1`. It is not an
  Atari executable and must not be loaded as one. `octl/gate.octl` is its sealed OCTL source.

## How a request flows

1. The client prompts `GHIDRA LIVE - SAMPLE NAME:`. Type a file name relative to the host input
   directory and press Return (1–79 characters).
2. It deletes any stale `H1:AGENT.RDY`, opens `H1:AGENT.REQ`, writes the name plus ATASCII EOL and
   closes it. The close is the commit point.
3. `host.py` claims the request atomically (`AGENT.REQ` -> `CLAIM.TMP`), validates the name
   (`[A-Za-z0-9][A-Za-z0-9._-]{0,78}`, resolved inside `--input-dir`), runs the OCTL gate, snapshots
   and queues the file.
4. The bridge polls the job, verifies the report SHA-256, and publishes `AGENT.RPT`, then `AGENT.RDY`.
5. The client opens `H1:AGENT.RDY` repeatedly until it appears, closes it, reads `H1:AGENT.RPT` byte
   by byte and prints it to `E:`. It returns to DOS (or the loader) when finished.

A job that fails still produces a short ATASCII failure report, so the client never hangs on an
error. If the bridge itself is stopped, press **Atari BREAK** to leave the wait loop; the client has
no clock and claims no timeout.

## Start the host

Place this directory next to `ghidra-local-agent`. Paths used for this directory, Ghidra, Java and
state must avoid Windows `cmd` metacharacters (`% ! & | < > ^`, quotes) because Ghidra's batch
launcher uses `cmd`.

```powershell
cd C:\path\to\atari-ghidra-agent
New-Item -ItemType Directory C:\path\to\mailbox
py -3 host.py --input-dir C:\path\to\samples --atari-mailbox C:\path\to\mailbox --port 18767
```

The mailbox must be an empty, private directory (no `agent.req`, `claim.tmp` or `agent.rdy` left
over). The printed bearer token belongs to the HTTP API; the Atari path does not use it, because its
authority boundary is the mailbox directory's filesystem permissions.

The HTTP API is `/v1/health`, `/v1/audit`, `/v1/jobs`, `/v1/jobs/{id}`, `/v1/jobs/{id}/report`, and
optional `/v1/jobs/{id}/interpret` with `--model` and a separately installed Ollama server. Both
clients share one queue and one audit chain.

`/v1/audit` returns the chain tip, the record count, the algorithm and the SHA-256 fingerprint of
`state/audit.key`; copy the tip somewhere outside the state directory if you want the head anchored.
The service prints the same fingerprint at startup.

### HTTP ceilings

| bound | value | answer above it |
|---|---|---|
| request body | 8 KiB | 413 |
| request headers | 8 KiB | 431 |
| input file | 100 MiB | OCTL refusal (code 3) |
| open sockets | 32 | 503 |
| concurrent calls | 4 | 503 |
| methods | GET, POST | 405 with `Allow` |
| chunked body | not accepted | 411 |
| absolute-form target | not accepted | 400 |
| job listing | `?limit=` 1–1000, default 100 | newest first |

A fifth concurrent call is refused rather than queued, so the service cannot be made to accumulate
waiting threads. Jobs themselves queue behind one worker.

## Run the Atari client (Atari800)

Atari800 is the tested host: its `H:` device provides the mailbox, and no SIO or network driver is
needed. One emulator run is one client; do not run two Atari sessions against one mailbox.

```powershell
atari800.exe -xl -xl-rev altirra -nobasic ^
  -H1 C:\path\to\mailbox -hreadwrite ^
  -run C:\path\to\atari-ghidra-agent\atari\GHIDRA.OBX
```

`-hreadwrite` is required (the default is read-only); `-H1` must be the same directory as
`--atari-mailbox`. Type the sample name, press Return, and wait. The report scrolls on `E:` and is
bounded to program metadata plus the first 40 function names and addresses; the full decompilation
stays in the host's JSON report.

On real Atari hardware there is no built-in `H:` device: this build assumes an emulator host device
of that name (or an equivalent device that exposes the same files). A FujiNet `N:` transport or an
`SIO` protocol is **not** implemented. Case-insensitive host filenames (Windows) are assumed: Atari
requests `H1:AGENT.REQ`; the bridge uses lowercase names on disk.

## Components

* `host.py` — the adapted single-user loopback service: bounded input, snapshot hashing, queue,
  Ghidra subprocess, report integrity, persisted jobs, optional model, audit chain, plus the Atari
  mailbox bridge.
* `atari/bridge.py` — mailbox protocol: atomic claim, name validation, job wait, SHA-256 check,
  bounded ATASCII rendering, atomic publication.
* `atari/agent.asm` / `atari/GHIDRA.OBX` — the 6502 client. `agent.lst` is generated by the
  assembler and is not shipped.
* `atari/export_report.py` — the renderer used by the bridge; its CLI remains for manual inspection
  or disk-image copies.
* `octl/gate.octl`, `octl/gate.obx1` — sealed dispatch unit with six host-derived predicates:
  `in_scope`, `regular`, `size_ok`, `queue_ok`, `permit` and `audit_ok`. Each has its own refusal
  code and reason; the unit emits `ALLOW\n` only when all six hold.
* `wheel/` — Cartwheels `chain` 1.0.0 output, used for audit linking; `SOURCE_TRACE.json` records
  hashes.
* `ghidra_scripts/AgentReport.java` — bounded Ghidra report script.

`host.py` runs the OCTL gate through the supplied OCTL Runtime API in-process. The host recomputes
every predicate and refuses a disagreement; the gate itself cannot inspect files or authenticate
users. `permit` is the authenticated caller, not a claim about an external party, and `audit_ok` is
"the chain verified and the state root is writable". The earlier `mutation` bit was removed because
the host always passed 0, so that refusal row tested nothing. Each attempt, including refusals,
writes the full OVM receipt into the audit chain.

The chain is **HMAC-SHA256** under `state/audit.key` (32 random bytes, created once with `O_EXCL`,
readable only by the service account as far as the OS enforces it). Linking is
`HMAC(key, previous_hash || sha256(canonical body))`, so editing a row or the order of rows requires
the key. A missing key beside an existing chain is an error, not a silent re-key. This is still a
local secret: anyone who can read the key and the chain can rewrite both; the protection is against
accidental or partial edits and against processes without read access to the key.

Dependencies are referenced, not copied: Python 3.9+, `C:\E_drive\languages\OCTL_1.0.1\OCTL_1.0.1`
and `C:\E_drive\languages\OCTL_Runtime` (override with `OCTL_HOME` / `OCTL_RUNTIME`), plus the
existing `ghidra-local-agent\components\ghidra_12.2_PUBLIC` and `jdk-25.0.5.1+2` (override with
`--ghidra` / `--java`). Ghidra and Java remain large; the saving is not duplicating them. The OCTL
package states no licence was chosen; Cartwheels and OCTL Runtime reserve copyright. This is a
local-use package, not a redistribution claim for those dependencies.

## Security and evidence limits

The mailbox is a local directory, not an authenticated channel: any process or user able to write it
can submit names resolved inside `--input-dir`. Restrict its permissions to the account running the
host and the emulator. The HTTP token is likewise a bearer secret printed to the console; it is not
a signature and it changes on every restart. Path containment, symlink handling and the concurrent-replacement caveat are
the same as the original service. Ghidra parses untrusted formats: use a low-privilege account and
an isolated VM for hostile binaries. OCTL receipts prove which bytes and parameters OVM computed,
not that the host's evidence is true, nor authorship, authority or fitness. The optional model is
unverified and can be misled by text embedded in the binary. No real Atari hardware, SIO transport,
or timing behaviour has been tested.

## Wash application (SSC v3.0.1)

The release is also run through the Synthetic Sentience component wash. Three components were
selected for their proximity to this subject's mechanism, and three controls from each:

| component | why | controls |
|---|---|---|
| SSC-113 Tool-Observation Interface | Ghidra output is the observation the agent acts on | 021 input contract, 022 output contract, 058 integrity |
| SSC-124 Cross-Module Messaging Protocol | host, worker and Atari client are a message path | 017 state transitions, 027 authorization, 030 conformance |
| SSC-141 Uncertainty Self-Assessment | a decompilation is uncertain and binary text is untrusted | 015 uncertainty, 052 untrusted input, 007 risk |

That is **9 of 2,050 controls and 90 of 20,500 tasks** (0.44%), stated as a selection rather than
coverage. `wash/WORKFLOW_SERIES.md` names all ninety tasks; `wash/SERIES_LEDGER.csv` gives each
one an artifact, a command or a named human act, a disposition and the artifact's SHA-256;
`wash/WASH_VERDICT.md` reports **69 PASS, 4 FAIL, 17 BLOCKED**, with every blocked ID listed.
The four FAILs are honest gaps: no incident-response runbook (twice), no test that forces the
truncation/timeout path, and no corruption test for the uncertainty metadata. The BLOCKED rows
are the independent reviews, owner assignment and institutional sign-offs this wash cannot
perform for itself. `wash/build_wash.py` regenerates the record, and `verify.py` re-checks the
row count, uniqueness, dispositions, evidence existence and evidence hashes.

## Tailored package for two subjects (wash1)

`wash1/` applies the EA-GAP09 Edge Observability series to this repository (6 WL packages,
108 controls, 1,296 tasks) and then tailors **one** package that runs two subjects through the
same controls:

| tag | subject |
|---|---|
| A | this repository |
| B | `UPS-006__ghidra-1.5.0` (read-only, hashed in place) |

`wash1/TAILORED_PACKAGE.md` states why three packages (WL052 event ordering, WL065 uncertainty,
WL089 salience) and six controls (C001, C005, C009, C013, C051, C092) fit both.
`wash1/TAILORED_LEDGER.csv` holds **432 rows** — every task once per subject —
and `wash1/TAILORED_VERDICT.md` reports the two outcomes separately:

- **A: 180 PASS, 18 FAIL, 18 BLOCKED. B: 162 PASS, 36 FAIL, 18 BLOCKED.**

The single real difference it surfaces: **step 6, instrumentation, passes for A and fails for B.**
A appends every attempt to an HMAC receipt chain with an anchorable tip; B records one `LIVE.json`
probe and logs nothing at runtime, so it cannot say what it did. Both fail step 10 (no capacity
pass) and both leave step 12 blocked on institutional acceptance.

`wash1/build_wash1.py` and `wash1/build_tailor.py` regenerate both records; `verify.py` checks row
counts, pairing, artifact existence and every hash on both sides.

## wash2 (SSC implementation candidates)

`wash2/` applies the EA-GAP09 series over the SSC-001–105 implementation wash: 6 packages,
18 controls each, 10 phases per control — **108 controls, 1,080 task rows** in
`wash2/SERIES_LEDGER.csv`, 840 PASS / 96 FAIL / 144 BLOCKED. The wash's own packages report
1,000 tasks dispositioned and **0 closed**; this record keeps that closure state.

A second tailored package runs two subjects through three of those components (SSC-041 invariant
detection, SSC-080 novelty, SSC-081 uncertainty) and six controls (charter, evidence package,
uncertainty, immutable audit trail, latency budget, deterministic replay):

| | PASS | FAIL | BLOCKED |
|---|---|---|---|
| A: atari-ghidra-agent | 132 | 24 | 24 |
| B: UPS-006 1.5.0 | 129 | 27 | 24 |

**360 paired rows** in `wash2/TAILORED_LEDGER.csv`. The subjects differ in exactly three rows —
the telemetry phase of CTRL-077, where A passes and B fails — and `verify.py` enforces that
exactly-three, telemetry-only difference so a future edit cannot quietly claim more.

## wash3 (SCA + SSC + WFCC)

`wash3/` applies EA-GAP09 across all three of wash3's collections — 8 packages, **141 controls,
1,584 task rows** (1,302 PASS / 48 FAIL / 234 BLOCKED) — with each control's own item count
(12–15 SCA items, 10 SSC phases, 12 WFCC actions) generated from the series' task range.

The tailored package takes SSC-113, C26 and SCA-58, first six controls each, and runs both
subjects: **408 paired rows**, A 170/0/34 and B 164/6/34. The six differing rows are C26's
telemetry action T08 — A receipts every attempt, B records nothing at runtime. No capacity phase
falls inside those six controls, so the capacity gap appears only in the full ledger.

## wash4 (absent)

`wash4/` records a wash that **does not exist on this machine**: the path is absent and
`WASH_MASTER_INDEX.md` describes it as "empty — skipped", with no series. The record therefore
carries **0 packages, 0 controls, 0 tasks** and a **NOT-APPLICABLE** verdict, rather than inventing
rows against a series that is not there. `wash4/build_wash4.py` re-checks the path and will demand
re-application if files ever appear.

## wash5 (SLLM v2.0.0)

`wash5/` applies EA-GAP09 over six SLLM components (prediction, belief state, belief update,
reasoning-state tracking, reasoning trace, feedback): **108 controls, 2,700 task rows** — 2,082
PASS / 246 FAIL / 372 BLOCKED. Task text comes from each package's `evidence/task_status.csv`; the
package's own status is recorded but not copied, because it describes the package, not this subject.

The tailored package (SLLM-019, SLLM-039, SLLM-058; first six controls each) gives **900 paired
rows**, A 360/36/54 and B 360/36/54. Unlike wash1–wash3 there is **no divergence**: none of these
control tasks asks for runtime telemetry instrumentation, so A's receipt chain and B's silence are
never contrasted. The telemetry gap is control-dependent, not a property of the pair.

## wash6 (SSC v3.0.1, the bot's own series)

`wash6/` applies EA-GAP09's **own** six-component selection — SSC-095 Experience Store, SSC-112
Language Interface, SSC-113 Tool-Observation, SSC-164 Prediction-Error Learning, SSC-173 Performance
Feedback, SSC-180 Language-Prior Leakage — over 18 controls and 10 tasks: **1,080 rows**
(840 PASS / 96 FAIL / 144 BLOCKED). This is distinct from the earlier `wash/` pass, which chose a
narrower three components (113/124/141); that record stands as the narrower one.

The tailored package (095, 112, 113; first six controls) gives **360 paired rows**:
A 150/0/30 and B 144/6/30. The six differing rows are all *State observability and diagnostics* —
A receipts every attempt, B records nothing at runtime.

## Audit (1.2.0)

`AUDIT.md` records a line-by-line pass over this repository (**A**) and `UPS-006` 1.5.x (**B**),
with each finding's severity and disposition. High-severity fixes:

- **A:** the audit chain verified the whole file on every append (O(n²)) — now verified once, with a
  cached tip; Ghidra timeouts killed only the `cmd` wrapper, leaving java alive — now the process
  tree is killed; malformed reports or model replies dropped the connection — now JSON 500; the
  Atari bridge could die if a receipt failed to write — now guarded.
- **B:** the sandbox had **no runtime telemetry**; it now keeps per-request counters and a
  p50/p95 latency window, exposed at `/health` and `/version`, with one `TELEM` line per request on
  stderr. B is 1.5.1; its unit, seal, receipt and served bytes are unchanged and its own verify
  still passes 34/34.

Remaining accepted gaps (no capacity measurement, local HMAC key, unanchored head, B's no-token
loopback trust, B's stale `octl_home.txt`) are listed with reasons rather than fixed.

## Verified and declared

Kept apart on purpose, the way a reader can disagree with either.

**Verified by `verify.py` alone** (no network, no Ghidra, no OCTL install): the package hashes match
`SHA256SUMS.txt` and no file is unlisted; the OCTL image's seven sections are contiguous and its
SHA-512 trailer recomputes; the seal inside the image equals the `@seal` line of the source; the
Atari file parses to EOF with `RUNAD = $2000` at a segment start; the version, checklist and test
inventory agree.

**Verified only by running the service**: that Ghidra produces the reported functions and
decompilation, that the Atari client completes the mailbox round trip, and that the gate refuses
what it claims. `verify.py` cannot decide these; the tests below can.

**Declared, not proven**: that the quality of a decompilation is sufficient for a given analyst;
that HMAC under a local key is equivalent to an external signature; that the Atari800 `H:` mailbox
models the transport a real machine would use; and that the OCTL gate constrains anything beyond the
six booleans the host supplies. The receipt covers the gate, not Ghidra's work.

## Verification

All checks below were run on this machine.

* `py -3 verify.py` — the offline repository harness: 24 checks over hashes, the OBX1 trailer, the
  source/image seal, the Atari container, the version and the documented limits. `--write`
  regenerates `SHA256SUMS.txt`; `--json` emits the same result as data.
* `tests\test_verify.py` — a clean copy passes, a one-byte change to a hashed file fails, and a
  flipped OBX1 trailer byte fails.
* `tests\integration_test.py` — real Ghidra run on the shared JDK PE fixture: 227 functions,
  decompilation present, authorization, scope denial, 405/413/411/431 ceilings, audit tip and
  tamper detection, wrong-key rejection, model stub.
* `tests\test_live_bridge.py` — the assembled 6502 client, executed with `py65` and a mocked
  Atari800 CIO, starts a **real** Ghidra job through the mailbox and asserts the returned report
  (`STATUS: COMPLETED`, `FUNCTIONS: 227`, `PORTABLE EXECUTABLE`). Requires `py65`.
* `tests\test_atari.py` — 6502 client against a host-backed CIO mock: stale `RDY` handling, request
  bytes, successful read-back, empty input. Requires `py65`.
* `tests\test_bridge.py` — partial writes are not claimed; traversal and overlong names are rejected;
  a failure still publishes a report.
* `tests\test_octl.py` — all 64 gate input combinations against an independent Python oracle, six
  distinct refusal codes, source/image equivalence, receipt replay and tampered-image rejection.
* `tests\test_corpus.py` — the supplied OBX corpus parser accepts the client under strict, atari800
  and tools profiles with a byte-exact round trip (3 segments, RUNAD `$2000`, only informational
  S013). Set `OBX_CORPUS` if the corpus moves.
* `py -3 -m unittest discover -s wheel\tests -t wheel` — generated receipt-chain tests.
* Real Atari800 7.2.1 run (`-xl-rev altirra`, `-hreadwrite`): the client created `AGENT.REQ`,
  submitted a live job, and read the 1,357-byte report through the `H:` device (1,358 `HHREAD`
  operations including the final EOF probe), closing each failed `RDY` attempt. This confirms
  emulator I/O; it does not confirm screen legibility or hardware timing.

Rebuild the client with `mads atari\agent.asm -o:atari\GHIDRA.OBX`. Re-seal the OCTL unit with the
supplied `octl.py seal ... --write`, then `build ... -o octl\gate.obx1`; the host refuses to start if
source and image disagree. Seals and receipts are integrity artefacts, not signatures.
