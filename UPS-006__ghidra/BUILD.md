# The build of UPS-006

UPS-006 - Ghidra - is not only described in this repository; it is built, sealed and
callable. The build is a sealed **OCTL/1.0** unit, written in the Octet Columned Technical
Language of `Project12k/languages/OCTL_1.0.1`, and every construct the unit borrows comes
from the language suites collected in `Project12k/languages`. No other language is drawn on.

## What runs

| artifact | what it is |
|---|---|
| `build/agent.octl` | the sealed source: a table of rows, one octet operation per row |
| `build/agent.obx` | the compiled OBX1 image (1271 bytes, sha512 `3dd1cfbad5fb541862aa9e8989dbefa969321ad3bcb80b89509946a088f4e38211ad39b5344378d8758449432971e940a622c25d5d0cf36d72536bcd272888cd`) |
| `build/charter.txt` | the MSSL 0.3 control document the unit reads |
| `build/charter_refused.txt` | the same document with `permit=0`, for the refusal path |
| `build/receipt.json` | the OCTL receipt: input, output, parameters, state and their digests |
| `build/output.txt` | the bytes the unit delivered |
| `build/LIVE.json` | the evidence of a real call: health, a run and a refusal |
| `sandbox.py` | the headless sandbox, bound to 127.0.0.1 only |
| `sandbox_client.py` | a loopback client that posts a control document to the sandbox |

## The mechanism in the unit

The unit reads the charter as an **MSSL 0.3 sealed control document** - the shape the MSSL
Writers Corpus gives its documents - and does four things in order:

1. **frame** - the header `MSSL/0.3` must sit at the first octet;
2. **gate** - `permit=1` must be present, a `stop=` clause must be present, and the
   `unit=UPS-006` line must name this agent: the JA21 JA Agent vocabulary of approvals,
   bounded plans and a declared stopping rule;
3. **seal** - the kappa seal, SHA-256 over the whole document, the digest the MSSL corpus and
   the MSSLB-LX and QCTL frame seals use;
4. **envelope** - read the body and report its floor and ceiling octets.

The receipt is written in the EDHX / ED Language Studio convention that OCTL adopted:
SHA-512 over `tag NUL payload` for every digest the machine owns.

The mechanism the unit carries is **Quality space and representation geometry** (E12, class T9/D9), and this is how it
appears in the octets: the unit does not argue about the mechanism, it executes one step of it
over the charter and returns a receipt that pins the result.

## Where the vocabulary comes from

| element | suite in `Project12k/languages` | what it contributes |
|---|---|---|
| the row table, `@unit`, the OBX1 image, the receipt, FAIL/CHECK/trap endings | `OCTL_1.0.1` | the language and its two machines |
| the `MSSL/0.3` document shape, the kappa seal, the sealed control document | `MSSL_WRITERS_CORPUS_1.0.0-main` | the record the unit reads |
| frame and bundle seals, SHA-256 over a frame | `MSSLB_LX_MCRT_K_MSSL_S_COMPENDIUM_LEARNED_LANGUAGE_SYSTEM_3.0.0`, `QCTL_..._1.0.0_RC1_DEVELOPMENT_CANDIDATE` | the seal convention |
| tag NUL payload digests, container footer, hash-chained ledger | `EDHX_Entangled_Data_Hologram_1.0.0` | the receipt convention |
| permit, approval, bounded plan, stopping rule, replay | `JA21-JA-Agent-Language-Suite-1.0.0-main` | the gate vocabulary |

## Call it

    python sandbox.py --port 18385
    python sandbox_client.py http://127.0.0.1:18385 --health
    python sandbox_client.py http://127.0.0.1:18385 --charter build/charter.txt
    python sandbox_client.py http://127.0.0.1:18385 --text "permit=0"

The sandbox binds `127.0.0.1` and refuses any other client address. It answers
`GET /health`, `GET /version`, `GET /seal`, `GET /charter`, `GET /source`,
`GET /source/<path>` and `POST /run`; a `POST /run` with an empty body runs the
default charter. The toolchain is found through `OCTL_HOME`, or
through `octl_home.txt`, which pins `C:\Users\russe\Desktop\Project12k\languages\OCTL_1.0.1\OCTL_1.0.1`.

## What the live call proved

Checked 2026-11-27T20:02:56Z, on the reference machine, over loopback.

| call | result |
|---|---|
| `GET /health` | `live`, unit `agent.ups-006` |
| `POST /run` with `build/charter.txt` | `OK`, output `OK UPS-006 kappa=e3826baa52ff6a60d4268343d0e12f762bba4f42a2ef763de0f8a0f7847b288c floor=10 ceiling=121 bytes=196` |
| `POST /run` with `permit=0` | `REFUSED` |

A receipt proves that this sealed program, on these input bytes, produced these output bytes
under OVM/1. It does not prove that the program is the right program, that the bytes mean what
anyone says they mean, or that anyone may act on them.

## Digests

| object | digest |
| --- | --- |
| source seal | `sha512:0d25399fdbd3471b7d1e2ce616a6da7df8c8ee6e625a4ab4de2284bb021ed11f697b797d14213536026831b2af9e7c75005f5f6b3d7b53c4b8b9dfa09a9c56ba` |
| charter sha256 | `e3826baa52ff6a60d4268343d0e12f762bba4f42a2ef763de0f8a0f7847b288c` |
| input sha512 (receipt) | `864a7c1539da89c277d342f654836139abdc6835a110c543098dd650b6abb503a886b3218867e5bb83877430b45afe41d8f38acf134e512531ae07deffd0d6a6` |
| output sha512 (receipt) | `364875de0dce4a91ab52c1677add79b1d20e641fd359e5c0f0ad99bb84d17de41f18b93c600c5409535637112e16281ac95f5698f874a209215a133f246c998d` |
| OBX1 sha512 | `3dd1cfbad5fb541862aa9e8989dbefa969321ad3bcb80b89509946a088f4e38211ad39b5344378d8758449432971e940a622c25d5d0cf36d72536bcd272888cd` |
| state sha512 (receipt) | `0ae555d6acf10821a1070df4a2af6f07a8259d9b1a46d8137f82db12d0752e6167abb41cf7de415753082b70256a8bd9fbc1eab8cb64e740156e8c65986dab69` |

## Re-run it offline

    python verify.py

The harness reads `build/` as files: the sealed source, the OBX1 magic, the receipt
status, the pinned seal and `build/LIVE.json`. It opens no connections of its own; the
live call belongs to `sandbox.py` and `sandbox_client.py`.

## The hardened surface

Since 1.2.0 the sandbox in front of this unit is bounded: 64 KiB of body, 8 KiB of headers,
1 MiB of output, four concurrent calls, 10 seconds per request, 60 seconds per run; GET and
POST only; a loopback Host only. `GET /version` answers the agent, the component, the version
and every limit. The unit and its seal did not change - `HARDENING.md` says why and what was
measured.

## The catalogue pass

Version 1.3.0 reads the whole catalogue and copies the rows that name this agent into
`CATALOG.json`: the design, the programmes its evidence cites, every evidence row, the
routes that carry its design id, and the handoff records that share its vocabulary. Every
catalogue file is hashed and checked against the publisher manifest. `RESOURCES.md` is the
prose; `COMPONENT_GRAPH.svg` is the redraw. Checks C19 to C22 hold the record, the scan,
the redraw and the prose to what is on disk.

## The 1.4.0 wash pass

The wash record binds this repository to the three source libraries of the wash plan and
the KerJEPA monograph; it plans and does not execute. `WASH.json` is the record,
`WASH.md` the readable form, C23 to C26 hold it to disk.

## The 1.5.1 source pass

Version 1.5.1 makes the whole mirror addressable without serving a byte of it.
`build/SOURCE.json` records 20502 files, 211439297 bytes, an extension histogram, a
top-level histogram and one corpus digest (sha256 over the sorted `path<TAB>sha256<LF>`
lines of MANIFEST.json). The sandbox answers `GET /source` with that index and
`GET /source/<path>` with the bytes and sha256 recorded for one file; the answer is read
from MANIFEST.json, and `content_served` is false in every response. A path with `..`,
a backslash, a NUL or more than 512 characters is refused with 400, and a path that is
not in the mirror answers 404.

The same pass closes two surface gaps the audit found: a chunked body no longer falls
back to the default charter (411), and the connection table is bounded at 32 sockets
above the four-call run gate. `verify.py` grows from thirty-two to thirty-four checks;
C27 recomputes the corpus digest, C28 reads the recorded probe.
