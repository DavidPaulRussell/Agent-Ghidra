# Source notes - UPS-006

The directory `source/` is a snapshot of `50_UPSTREAM/ghidra-master` taken on 2026-11-27. It is evidence for the claims in this repository, so it is copied rather than linked and never edited afterwards.

## What the mirror keeps

Text and code: source, configuration, schemas, manifests, prompts, tests, documentation. The snapshot holds **20502 files, 211.4 MB**.

## What it leaves out

26 files, 113.2 MB, were deliberately not copied:

| reason, extension | files |
|---|---|
| oversize .json | 12 |
| binary blob .dll | 6 |
| binary blob .exe | 3 |
| oversize .gdt | 2 |
| binary blob .so | 2 |
| binary blob .zip | 1 |

The exclusions are mechanical, not editorial:

- build and runtime directories: `node_modules`, `.git`, `__pycache__`, `.venv`, `target`, `.next` and their kin;
- opaque containers: `.zip`, `.tar`, `.7z`, `.iso`, `.exe`, `.dll`, `.so`;
- weights and databases: `.pt`, `.safetensors`, `.onnx`, `.gguf`, `.sqlite`, `.db`;
- any single file above four megabytes.

Nothing is deleted at the source. The original directory is untouched; this is a copy with a declared policy.

## Addressable in the agent

Since 1.5.0 the mirror is not only stored but addressable. `build/SOURCE.json` records the
file count, the byte total, an extension histogram, a top-level histogram and one corpus
digest: sha256 over the sorted `path<TAB>sha256<LF>` lines of MANIFEST.json. The sandbox
answers `GET /source` with that index and `GET /source/<path>` with the record of one
mirrored file. A path is resolved under `source/` only; `..`, a backslash, a NUL, an empty
path or more than 512 characters is refused, and a path that is not in the mirror answers
404. The response carries bytes, sha256 and `content_served: false`: the agent answers for
the mirror, it does not serve it.

## Counting

MANIFEST.json records the same numbers and the exclusion list rests on them. If the two
disagree, verify.py fails check C07; if the index and the manifest disagree, C27 fails.
