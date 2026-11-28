# Hardening - UPS-006

Version 1.2.0 hardens the surface, not the mechanism. The sealed unit in `build/agent.octl`
is unchanged: the same seal, the same receipt, the same answer. What changed is everything a
caller can reach, and everything this repository will accept as evidence.

## The boundaries

| boundary | value | why |
|---|---|---|
| request body | 65,536 bytes | a control document larger than this is not an MSSL 0.3 document |
| header block | 8,192 bytes | a long header is a way to spend someone else's memory |
| response body | 1,048,576 bytes | the unit answers in a few hundred bytes; a cap keeps it so |
| concurrent calls | 4 | one machine, one unit, a bounded queue |
| open connections | 32 | idle sockets are threads too; the table is bounded above the run gate |
| path characters | 512 | a manifest key longer than this is not a mirrored file |
| request timeout | 10 seconds | a slow reader is disconnected |
| run timeout | 60 seconds | the unit gets a minute, then the caller gets a TIMEOUT |
| methods | GET, POST | everything else answers 405 with an Allow list |
| host header | loopback names only | a rebound name resolves to 127.0.0.1, so the name is checked too |
| files served | none | no path from the request reaches the disk |

Response headers are fixed: `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`,
`Referrer-Policy: no-referrer`. The server names itself `octl-sandbox/1.2` and does not
advertise the Python version.

## What the audit found

The audit parsed every file outside `source/`, line by line: 25 files, 124581 lines, 6 JSON, 0 CSV,
3 Python, 6 Markdown, 41 OCTL rows.

Mechanical defects were fixed in place:

- `AGENTSPEC.json`: CRLF line endings
- `AGENTSPEC.md`: CRLF line endings
- `CLASSICAL_IMAGE.svg`: CRLF line endings, no final newline
- `EQUATIONS.md`: CRLF line endings
- `SOURCE_NOTES.md`: CRLF line endings
- `WORKFLOW.json`: CRLF line endings
- `octl_home.txt`: CRLF line endings

## Why the unit was not rebuilt

Rebuilding the unit would change its seal, its image digest and its receipt, and the receipt is
the only thing that ties this repository to a run that actually happened. The boundaries above
are enforced before the unit is reached, so the unit sees at most 64 KiB and at most four
callers, and it is stopped after 60 seconds. The seal in `build/receipt.json` still matches
`build/agent.octl`, and check C12 still proves it.

## The 1.3.0 pass

The catalogue pass moves no boundary: the same body, header, output, concurrency, timeout,
method and Host limits apply, and the same fixed headers are sent. It adds four checks over
the catalogue record and the redraw, and those checks read files only.

## The 1.4.0 wash pass

The wash consolidation plan and the KerJEPA monograph were applied as a record, not as an execution.
`WASH.json` binds this repository to the three source libraries, inventories their components and source
tasks, and selects a level-1 candidate worklist. No task was executed; every record is `PLANNED` with a
null disposition, and no gate was evaluated. The hardened surface is unchanged, and `sandbox.py` reports
`octl-sandbox/1.4`.

## The 1.5.1 source pass

The audit read every file outside `source/` again and found four defects the earlier
passes had missed:

- `CHECKLIST.json` C18 pinned the changelog to the 1.3.0 entry, so a bump could pass while
  the log said nothing about it. C18 now derives the current version from `MANIFEST.json`
  and requires a dated heading for it.
- `sandbox.py` treated a chunked body as empty and ran the default charter, silently
  substituting an input. A `Transfer-Encoding` header is now refused with 411.
- an absolute-form request target was answered as a 404 on a path that was never a path;
  it is now refused with 400 in both methods.
- the server spawned one thread per connection with no ceiling above the four-call run
  gate; the connection table is now bounded at 32, and a caller above it is closed with 503.

The same pass makes the whole mirror addressable by metadata: `build/SOURCE.json` carries
20502 files, 211439297 bytes and one corpus digest, and `GET /source` and
`GET /source/<path>` answer from `MANIFEST.json` with `content_served: false`. No file is
served: the endpoint answers records, not bytes, and `C28` records that a traversal, a miss
and a chunked body are refused. `verify.py` now runs thirty-four checks; the unit is
unchanged and still sealed.
