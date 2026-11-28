# Changelog

## 1.2.0

Line-by-line audit of A and B (`AUDIT.md`), with fixes.

### A

- Audit chain: verify once at startup and keep the tip/count in memory; appends are O(1) instead of
  re-reading the chain (A-01).
- Ghidra timeout now kills the process tree (`taskkill /T` on Windows), not just the `cmd` wrapper,
  and reports a clear timeout error (A-02).
- Malformed reports and unexpected handler errors return JSON 500 instead of dropping the connection
  (A-03); report shape is validated before use.
- The sealed OCTL image is cached at startup (A-04).
- `GET /v1/jobs` takes `?limit=` (default 100, max 1000), newest first, with a count (A-05).
- A corrupt `job.json` is quarantined instead of aborting startup (A-06).
- The header cap counts the request line (A-07); state-dir failures are clean (A-08).
- The Atari bridge survives a failed receipt or publish instead of dying (A-09).
- `AUDIT.md` added; `verify.py` checks it (C53).

### B (UPS-006)

- Runtime telemetry added and exposed at `/health` and `/version`, plus one `TELEM` line per request
  on stderr; `Allow` is a real header; the header cap counts the request line. Version 1.5.1.
  The unit, its seal, the receipt and every served byte are unchanged; B's verify passes 34/34.


## 1.1.0

Ported from the UPS-006 1.5.0 review: repository-level verification, explicit HTTP ceilings, and a
checkable authority anchor.

- Added `CHECKLIST.json`, `SHA256SUMS.txt` and `verify.py`: 24 offline checks over the sealed unit,
  the OBX1 trailer, the Atari container, the package hashes, the version and the documented limits.
- Hardened the HTTP surface: 8 KiB headers (431), 8 KiB body (413), 100 MiB input cap unchanged,
  32 sockets and 4 concurrent calls (503 above either), 405 with an `Allow` header for other
  methods, 411 for chunked bodies, 400 for absolute-form targets.
- Replaced the audit chain's bare SHA-256 link with **HMAC-SHA256** under `state/audit.key`, created
  once with `O_EXCL`. Added `GET /v1/audit` returning the tip, count and key fingerprint so the head
  can be anchored outside the process.
- Replaced the sealed gate's always-zero `mutation` parameter with `permit` (the authenticated
  caller) and `audit_ok` (verified chain plus a writable state root). Six predicates, 64
  combinations, one distinct refusal code each.
- Version is reported by `/v1/health` and in `Server` headers.
- Added `tests/test_verify.py`: a clean copy passes, and tampering with a hashed file or the OBX1
  trailer fails the harness.
- Applied the SSC v3.0.1 component wash: 3 components, 9 controls, 90 tasks, each with a bound
  prompt, workflow series, ledger row and evidence hash. Verdict: 69 PASS, 4 FAIL, 17 BLOCKED.
  `wash/build_wash.py` regenerates the record; `verify.py` checks it.
- Applied the wash1 EA-GAP09 series (6 packages, 108 controls, 1,296 tasks) and added one tailored
  package running this repository and `UPS-006` 1.5.0 through the same controls, 432 paired rows.
  Verdict: A 180/18/18, B 162/36/18 (PASS/FAIL/BLOCKED). Checks C30-C34 added.
- Applied wash2's EA-GAP09 series (6 SSC packages, 108 controls, 1,080 tasks) and tailored a
  second two-subject package (SSC-041/080/081; 6 controls; 360 paired rows). Verdict: A 132/24/24,
  B 129/27/24, differing only on the telemetry phase. Checks C35-C38 added.
- Applied wash3's EA-GAP09 series across SCA, SSC and WFCC (8 packages, 141 controls, 1,584 tasks)
  and tailored SSC-113/C26/SCA-58 for both subjects (408 paired rows; A 170/0/34, B 164/6/34).
  Checks C39-C42 added.
- Recorded wash4 as absent/empty (path missing; master index says "empty — skipped"): zero-row
  NOT-APPLICABLE verdict, no invented tasks. Checks C43-C44 added.
- Fixed a Windows key-write defect found by an intermittent test: `os.open` defaulted to text mode,
  so a random key containing `0x0A` was stored as 33 bytes and the next restart rejected its own
  key. The key is now opened with `O_BINARY`; a 64-sample test covers it.
- Applied wash5's EA-GAP09 series over six SLLM components (108 controls, 2,700 tasks) and
  tailored SLLM-019/039/058 for both subjects (900 paired rows; A and B both 360/36/54, no
  divergence). Checks C45-C48 added.
- Applied wash6's own EA-GAP09 selection (6 SSC components, 108 controls, 1,080 tasks) and
  tailored SSC-095/112/113 for both subjects (360 paired rows; A 150/0/30, B 144/6/30, six
  observability rows). Checks C49-C52 added.

### Compatibility

A `state/` directory written by 1.0.0 has no `audit.key` and its links are bare SHA-256, so 1.1.0
refuses to start against it rather than inventing a key. Start 1.1.0 with a fresh state directory,
or move the old one aside; there is no silent migration.

## 1.0.0

- Atari 6502 client submits a job through the Atari800 `H:` mailbox, waits for `AGENT.RDY` and
  reads the rendered report to `E:`.
- Sealed OCTL/1.0 dispatch unit, Cartwheels receipt chain, headless Ghidra report script.
- Verified with a real Ghidra run, a 6502 emulator and the supplied OBX corpus.
