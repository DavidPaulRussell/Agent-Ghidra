# Audit — A (atari-ghidra-agent) and B (UPS-006), v1.2.0

Line-by-line reading of both codebases, end to end. Each finding names the file and function,
the defect or upgrade, and what was done. Line numbers are omitted on purpose: they move.

A is this repository. B is `C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra`.

## A — atari-ghidra-agent

| id | file | finding | severity | disposition |
|---|---|---|---|---|
| A-01 | host.py `receipt()` | every append re-read and re-verified the whole chain: O(n²) over a session | high | **fixed** — `scan_audit()` verifies once at startup; the tip and count are cached and appended in O(1) |
| A-02 | host.py `execute()` | `subprocess.run(timeout=…)` kills only `cmd`; the java child could survive and keep the project locked | high | **fixed** — `Popen` + `taskkill /T` on Windows, `kill()` elsewhere, then reap; explicit timeout error |
| A-03 | host.py `interpret()`, `do_GET` | a malformed report or an odd model reply raised `KeyError`/`AttributeError`, so the handler dropped the connection with no response | medium | **fixed** — report shape validated, handlers catch `Exception` and return JSON 500 |
| A-04 | host.py `octl_gate()` | the sealed image was re-read and re-parsed from disk on every submission | low | **fixed** — image bytes cached at startup after the source/image check |
| A-05 | host.py `do_GET /v1/jobs` | returned every job ever created, unbounded and oldest-first | medium | **fixed** — `?limit=` (default 100, max 1000), newest first, plus `count` |
| A-06 | host.py `main()` | one corrupt `job.json` aborted startup with a traceback | medium | **fixed** — quarantined as `job.json.bad` and skipped |
| A-07 | host.py `header_bytes()` | counted headers but not the request line | low | **fixed** — request line included in the 8 KiB cap |
| A-08 | host.py `main()` | `state-dir` creation failure produced a traceback | low | **fixed** — clean `parser.error` |
| A-09 | atari/bridge.py `serve_one()` | if `receipt()` or `publish()` raised (disk full), the exception escaped the handler and killed the bridge thread, leaving the Atari client waiting | high | **fixed** — both guarded; the loop also survives an unexpected `serve_one` failure |
| A-10 | host.py `load_audit_key()` | **found earlier by the suite**: `os.open` defaults to text mode on Windows, so a key containing `0x0A` was stored as 33 bytes and the next start rejected its own key | high | **fixed** — `O_BINARY`; covered by a 64-sample test |
| A-11 | host.py `enqueue()` | sample path is resolved then copied, so the file can be replaced between check and read (TOCTOU) | low | **accepted** — documented; the snapshot hash records what was analysed |
| A-12 | host.py | no capacity/throughput measurement; HMAC key is a local secret; the audit head is not externally anchored | medium | **accepted** — stated in README and every wash verdict; not silently claimed |
| A-13 | host.py `interpret()` | model reply is parsed without a schema; only the presence of `message.content` is checked | low | **accepted** — failure now returns 500 instead of dropping; output remains marked unverified |
| A-14 | verify.py | artifact hashes in the newer wash ledgers are tied to `host.py`/`verify.py`, so any edit requires regenerating all ledgers | low | **accepted** — `verify.py` reports the drift by task id; regeneration is scripted |

## B — UPS-006

| id | file | finding | severity | disposition |
|---|---|---|---|---|
| B-01 | sandbox.py | **no runtime telemetry**: `log_message` suppressed everything and no counter existed, so the sandbox could not say what it did (the one difference the tailored audits kept finding) | high | **fixed** — per-request counters, a 1,000-sample latency window (p50/p95), `GET /health` and `/version` expose them, and one `TELEM` JSON line per request goes to stderr |
| B-02 | sandbox.py `_method_refused()` | `Allow` appeared only inside the JSON body, not as an HTTP header | low | **fixed** — real `Allow: GET, POST` header |
| B-03 | sandbox.py `_too_big()` | the 8 KiB header cap did not count the request line | low | **fixed** |
| B-04 | octl_home.txt | pins `C:\Users\russe\Desktop\Project12k\languages\…`, which does not exist on this machine; `/run` is 503 until `OCTL_HOME` is set | medium | **accepted** — the env override works and is documented; a path list would be another machine's guess |
| B-05 | sandbox.py `_guard()` | no bearer token; authority is loopback + `Host` only | medium | **accepted** — it is a single-user local sandbox; documented, and the concurrency slot bounds abuse |
| B-06 | sandbox.py | no load, soak or capacity run | medium | **accepted** — caps exist (32 sockets, 4 calls, 10 s/60 s); no measured curve |
| B-07 | verify.py | B06/C28 read recorded `LIVE.json` / `SOURCE_PROBE.json`, so the checks attest rather than re-run | low | **accepted** — `BUILD.md` says so; the live probe is a separate program |
| B-08 | sandbox.py `run_unit()` | one `octl.py` subprocess per `/run`, temp file per call | low | **accepted** — 60 s bound; the unit is deterministic and small |

B's version moved to **1.5.1**; the OCTL unit, its seal, the receipt and every served byte are
unchanged. `MANIFEST.json` and `SHA256SUMS.txt` were regenerated for the edited files, and B's own
`verify.py` still passes 34/34.

## What is still not proven

Neither audit establishes decompilation correctness, external validity, security against hostile
binaries, real Atari hardware behaviour, or an external signature. A PASS in any wash record means
an artifact exists and was checked; it does not mean a reviewer accepted it.
