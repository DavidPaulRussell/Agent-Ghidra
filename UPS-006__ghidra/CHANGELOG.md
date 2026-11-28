# Changelog - UPS-006

## 2026-11-29 - 1.5.1

- Runtime telemetry: per-request counters (requests, refusals, errors) and a bounded latency
  window (p50/p95), exposed at `GET /health` and `GET /version`, and emitted once per request as a
  `TELEM` JSON line on stderr. This closes the instrumentation gap the wash audits found: the
  sandbox could not say what it did.
- `Allow: GET, POST` is now sent as a real header on 405, not only inside the JSON body.
- The header ceiling now counts the request line as well.
- No unit, seal, receipt or served byte changed; the OCTL unit and its image are untouched.

## 2026-11-29 - 1.5.0

Audited end to end again and made the whole mirror addressable from a live loopback agent.

- index: `build/SOURCE.json` - 20502 files, 211439297 bytes, extension and top-level histograms, corpus digest `75699539af5085268b5d2b1a008e2c5b8666a31a1d9d3629325a51375d9b8a75`.
- live: `GET /source` and `GET /source/<path>` answer from `MANIFEST.json` with `content_served` false; traversal 400, miss 404, chunked 411, absolute-form 400.
- hardening: `MAX_CONNECTIONS` 32, `MAX_PATH` 512, a connection ceiling on the server, disconnect-tolerant writes, validated `--port`.
- checks: `verify.py` thirty-four (C27 index, C28 live probe); C18 now derives the current version, C07 also compares bytes, C16 covers the new refusals.
- docs: AGENTSPEC constraints corrected from twelve checklist items to thirty-four; this log ordered newest first; BUILD.md and HARDENING.md carry the pass.
- unit: unchanged and still sealed (`sha512:0d25399fdbd3471b7d1e2ce616a6da7df8c8ee6e625a4ab4de2284bb021ed11f697b797d14213536026831b2af9e7c75005f5f6b3d7b53c4b8b9dfa09a9c56ba`).

### Open

- The mirror is addressable and pinned, not executed; the unit still enacts E12 rather than Ghidra.
- The endpoint proves the record; it does not prove the file on disk still matches until `verify.py` re-hashes it.


## 2026-11-28 - 1.4.0

The wash treatment applied.

- WASH.json written: subject binding, the inventory of all three source libraries, and a candidate worklist.
- selection: 8 components, 18 controls, 198 source tasks, all left PLANNED.
- monograph: 7 anchors with printed and PDF page numbers, cited as design context only.
- verify.py: thirty-two checks (C23-C26 added).
- no source task executed, no evidence collected, no disposition recorded.

## 2026-11-27 - 1.3.0

Audited against the whole catalogue: every resource read and hashed, the citing rows
copied, the binding redrawn, and four checks added over the record.

- catalogue: 29 files and 1620649 bytes read and hashed; 28 of 28 manifest lines matched.
- scan: 145 designs, 500 programmes, 702 evidence rows, 20 handoffs, 10 routes, 8 profiles,
  29 sources, 6 examples and 2 schemas; the CSV exports agree with the JSON.
- citation: design **M-A12**, 4 programme(s), 4 evidence row(s), 0 route(s), 1 handoff(s).
- redraw: `COMPONENT_GRAPH.svg`; the record is `CATALOG.json`; the prose is `RESOURCES.md`.
- checks: `verify.py` grows from twenty-four to twenty-eight; C19 to C22 cover the catalogue pass.
- version: `MANIFEST.json`, `AGENTSPEC.json`, `README.md` and this log all say 1.3.0.
- unit: unchanged and still sealed (`sha512:0d25399fdbd3471b7d1e2ce616a6da7df8c8ee6e625a4ab4de2284bb021ed11f697b797d14213536026831b2af9e7c75005f5f6b3d7b53c4b8b9dfa09a9c56ba`).

### Open

- A citation is not an implementation; the catalogue status says proposed, not built.
- Handoff matches are vocabulary scores, recorded, not claims that the record applies.

## 2026-11-27 - 1.2.0

Audited end to end, parsed line by line, hardened, and bound to a finished-future component.

- audit: 25 files and 124581 lines parsed outside `source/`; 8 mechanical defects fixed; 0 notes.
- component: **M-A12 - Labeling, adjudication and quality improvement agent** (`Data engineering and corpus construction`), with 3 programme(s): D00262, D00266, D00267.
- hardening: `sandbox.py` 1.2 adds header, body, output and concurrency ceilings, socket and run
  timeouts, a Host check, method and content-type refusals, fixed response headers and
  `GET /version`; `verify.py` 1.2 grows from eighteen to twenty-four checks.
- version: `MANIFEST.json`, `AGENTSPEC.json`, `README.md` and this log all say 1.2.0.
- unit: unchanged and still sealed (`sha512:0d25399fdbd3471b7d1e2ce616a6da7df8c8ee6e625a4ab4de2284bb021ed11f697b797d14213536026831b2af9e7c75005f5f6b3d7b53c4b8b9dfa09a9c56ba`).

### Open

- The component is cited, not implemented: the catalogue says so of every design it lists.
- The audit proves structure and integrity. It cannot tell whether the mechanism is the right
  mechanism, only that the repository is the repository it claims to be.

## 2026-11-27 - 1.1.0

The agent is built and live.

- build added: sealed OCTL/1.0 unit `build/agent.octl` (seal `sha512:0d25399fdbd3471b7d1e2ce616a6da7df8c8ee6e625a4ab4de2284bb021ed11f697b797d14213536026831b2af9e7c75005f5f6b3d7b53c4b8b9dfa09a9c56ba`),
  image `build/agent.obx` (1271 bytes), receipt `build/receipt.json`.
- charter added: `build/charter.txt`, an MSSL 0.3 control document; the unit read it and answered
  `OK UPS-006 kappa=e3826baa52ff6a60d4268343d0e12f762bba4f42a2ef763de0f8a0f7847b288c floor=10 ceiling=121 bytes=196`.
- sandbox added: `sandbox.py` binds `127.0.0.1:18385`, with `sandbox_client.py` and the live
  evidence in `build/LIVE.json`; `BUILD.md` states the unit row by row.
- harness extended: `verify.py`, eighteen checks, offline.

## 2026-11-27 - 1.0.0

First presentation of `50_UPSTREAM/ghidra-master` as an individual agent repository.

- snapshot taken: 20502 files, 211.4 MB; withheld 26 files, 113.2 MB.
- mechanism bound: E12 (Quality space and representation geometry), class T9/D9.
- documents written: README, AgentSpec (markdown and JSON), Equations, workflow, checklist, source notes, this log.
- plate rendered from the four rails: CLASSICAL_IMAGE.svg and .png.
- harness generated: verify.py, eighteen checks, offline.

### Open

- The binding of the source repository to E12 is declared, not proved. It has not been reviewed by a second party.
- The verification covers structure and integrity only. It cannot tell whether the original material works, because it never runs it.
