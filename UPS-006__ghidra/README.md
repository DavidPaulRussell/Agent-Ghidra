# UPS-006 - Ghidra

Version 1.5.1. Hardened at the surface, bound to one component of the
Finished Future catalogue, audited against every resource in it, and answerable
for every file in its mirror.

UPS-006 is an upstream capability: a substrate the rest of the catalogue builds on, extracted from `50_UPSTREAM/ghidra-master` and presented here as a single-agent repository.

It states one mechanism of the apparatus in full - **Quality space and representation geometry** (E12, class T9/D9, exact linear) - and keeps the working material of **Ghidra** as its substrate. A representation forms a Euclidean quality space exactly when its double-centred distance matrix is positive semidefinite.

> Schoenberg embedding and the metric of representations

## The mechanism in four rails

**Rail I - the classical statement.** The Gram matrix, effective rank, participation ratio, anisotropy and a collapse flag are computed; random projection keeps squared distances within a factor 1 +- epsilon with high probability.

**Rail II - the exact linear form.** Classical scaling turns squared distances into a Gram matrix by a linear map; Schoenberg makes Euclidean embedding a linear matrix inequality, with dimension equal to the rank. Anisotropy is linear in the cosine Gram matrix.

    B=-(1)/(2) J D^(2)J, J=I-(1)/(n) 1 1^T; D Euclidean B0, =rankB, aniso=(1^T(G_u-I) 1)/(n(n-1))

**Rail III - the 8S coupled-mechanics image.** On the lattice each of the eight S coordinates is a degree of freedom, and the coupling between them is this operator:

    g^(3)_ij<= g^(5)_ij, delta^(8) a metric <-> d_ij^2=B_ii+B_jj-2B_ij

**Rail IV - the continuum image.** Because G5 is constant and the cube convex, geodesics are straight lines and the quality space is flat. The just-noticeable-difference ellipsoid is the model discrimination threshold: two contents differ noticeably when their difference leaves the unit ball of G5.

The full development of each rail, with the symbols it fixes, is in [EQUATIONS.md](EQUATIONS.md). The plate that goes with it is [CLASSICAL_IMAGE.svg](CLASSICAL_IMAGE.svg) (raster: [CLASSICAL_IMAGE.png](CLASSICAL_IMAGE.png)).

## What is in the box

| file | purpose |
|---|---|
| [AGENTSPEC.md](AGENTSPEC.md) | the thirteen-tuple: principal, environment, observations, actions, authority, objective, constraints, policy, memory, update regime, oversight, stopping rule, evaluation |
| [AGENTSPEC.json](AGENTSPEC.json) | the same specification as data, for tooling |
| [EQUATIONS.md](EQUATIONS.md) | the primary mechanism on all four rails, plus the secondary mechanisms this repository also carries |
| [CLASSICAL_IMAGE.svg](CLASSICAL_IMAGE.svg) | the classical image: a drawn diagram of the mechanism, not a screenshot |
| [WORKFLOW.json](WORKFLOW.json) | the ten-phase operating cycle and its gates |
| [CHECKLIST.json](CHECKLIST.json) | the thirty-four checks that decide whether this repository is intact |
| [MANIFEST.json](MANIFEST.json) | provenance, equation binding, file inventory with hashes |
| [SHA256SUMS.txt](SHA256SUMS.txt) | hash of every file in the repository |
| [SOURCE_NOTES.md](SOURCE_NOTES.md) | what the mirror keeps, what it leaves out, and why |
| [COMPONENT.json](COMPONENT.json) | the finished-future component this agent carries, with its programmes |
| [CATALOG.json](CATALOG.json) | every catalogue file read and hashed, with the rows this agent cites |
| [RESOURCES.md](RESOURCES.md) | what the catalogue holds, what this agent uses, and what it cannot say |
| [WASH.json](WASH.json) | the wash treatment: source inventory, candidate worklist, gates, dispositions |
| [WASH.md](WASH.md) | the same treatment, readable |
| [COMPONENT_GRAPH.svg](COMPONENT_GRAPH.svg) | the binding redrawn: design, programmes, evidence, boundary |
| [HARDENING.md](HARDENING.md) | the boundaries, the catalogue and wash passes, and what the 1.5.1 audit found |
| [build/SOURCE.json](build/SOURCE.json) | the whole mirror as one index: counts, bytes, kinds and a single corpus digest |
| [build/AUDIT.json](build/AUDIT.json) | the line-by-line parse of every file in this repository |
| [verify.py](verify.py) | the offline harness that evaluates the checklist |
| [build/](build/) | the sealed OCTL unit, its image, its receipt and the live evidence |
| [sandbox.py](sandbox.py) | the headless loopback sandbox that serves the build |
| [source/](source/) | the curated snapshot of the original repository: 20502 files, 211.4 MB |

## Read it in this order

1. **This page** for the claim.
2. **[AGENTSPEC.md](AGENTSPEC.md)** for who acts, with what authority, and when it stops.
3. **[EQUATIONS.md](EQUATIONS.md)** for why the claim is exact rather than decorative.
4. **[CLASSICAL_IMAGE.svg](CLASSICAL_IMAGE.svg)** for the picture that the equations draw.
5. **[WORKFLOW.json](WORKFLOW.json)** and **[CHECKLIST.json](CHECKLIST.json)** for how the work is run and judged.
6. **[source/](source/)** for the material itself.

## Secondary mechanisms

The classifier scored every mechanism against this repository; besides E12 it found:

- **E22 - Ablation and attribution** (exact linear): Ablation and Shapley attribution are linear maps of the value function, and their continuum form is the Aumann-Shapley integral.
- **E17 - Contradiction and consistency** (exact linear; over f2 for polarity claims): A set of linear claims is contradictory exactly when some combination of them reads 0 = 1, and that combination is a certificate.

## The build

This agent is built as well as described. `build/agent.octl` is a sealed **OCTL/1.0** unit
(Octet Columned Technical Language, from `Project12k/languages/OCTL_1.0.1`); it compiles to
`build/agent.obx` and runs on the reference machine, and every construct it borrows comes from
the language suites in `Project12k/languages` - MSSL 0.3 for the sealed control document,
MSSLB-LX and QCTL for the frame seal, EDHX for the tag NUL payload receipt, and the JA21 JA Agent
suite for the permit, the bounded plan and the stopping rule.

The agent is live. `sandbox.py` serves it headless on `http://127.0.0.1:18385`
and refuses any client that is not on loopback:

    python sandbox.py --port 18385
    python sandbox_client.py http://127.0.0.1:18385 --health
    python sandbox_client.py http://127.0.0.1:18385 --charter build/charter.txt

The last live call: health `live`, run `OK`, refusal `REFUSED`.

| artifact | what it is |
|---|---|
| [build/agent.octl](build/agent.octl) | the sealed OCTL/1.0 unit |
| [build/agent.obx](build/agent.obx) | the compiled OBX1 image |
| [build/charter.txt](build/charter.txt) | the MSSL 0.3 control document it reads |
| [build/receipt.json](build/receipt.json) | the OCTL receipt of the run |
| [build/LIVE.json](build/LIVE.json) | the evidence of the live call |
| [sandbox.py](sandbox.py) | the headless sandbox, bound to 127.0.0.1 |
| [sandbox_client.py](sandbox_client.py) | the loopback client |
| [BUILD.md](BUILD.md) | the unit row by row, and the suites it draws on |

[BUILD.md](BUILD.md) states the mechanism of the unit and names the suite behind every construct.

## Verify

    python verify.py

The harness reads CHECKLIST.json, checks each item against the files on disk and exits non-zero if any check fails. It makes no network calls and needs nothing beyond the Python standard library.

The live sandbox is a separate program: `python sandbox.py --port 18385` binds `127.0.0.1` only, and `sandbox_client.py` calls it over loopback.

## Provenance

| field | value |
| --- | --- |
| source repository | `50_UPSTREAM/ghidra-master` |
| lane | 50_UPSTREAM - Upstream Capability Substrate |
| mirrored | 20502 files, 211.4 MB |
| withheld from the mirror | 26 files, 113.2 MB (blobs and oversize files, declared not deleted) |
| built by | catalogue-builder 1.0.0 on 2026-11-27 |

The mirror is evidence, not decoration: every claim above is meant to be traceable to a file under `source/`. Where it is not, the claim is marked *declared* in AGENTSPEC.md rather than presented as verified.

## The component it carries

This agent carries **M-A12 - Labeling, adjudication and quality improvement agent** (agent, Data engineering and corpus construction), design M-A12 of the Finished Future Agentic
Systems Catalog v1.0.0, release e6e96069057739ac. The design is a proposal, not a program:
the repository cites it, adopts the four practices below, and records the programmes whose
evidence the design rests on. `COMPONENT.json` holds the same binding as data.

| programme | domain | reported verdict |
|---|---|---|
| D00262 | Data engineering and corpus construction | complete |
| D00266 | Data engineering and corpus construction | complete |
| D00267 | Data engineering and corpus construction | complete |

The four practices are the ones the catalogue execution designs share, and the ones the OCTL
unit already enforces: a permit before any effect, a declared stopping rule, a receipt for
every run, and a refusal that is an answer. The verdicts above are archive-reported values;
nothing here re-runs a campaign.

## The hardened surface

Version 1.5.1 puts a ceiling on everything a caller can spend: 64 KiB of body, 8 KiB of
headers, 1 MiB of output, 32 open connections, four concurrent calls, 512 characters of
path, 10 seconds per request and 60 seconds per run. `sandbox.py` answers 405 to any other
method, 413 above the body cap, 431 above the header cap, 415 to a content type it does not
accept, 411 to a chunked body, 400 to an absolute-form target or a crafted source path, and
403 to a caller or a Host that is not loopback. `HARDENING.md` states each boundary and why
it is there; `build/AUDIT.json` is the line-by-line parse of this repository. The unit
itself is unchanged: same seal, same receipt, same answer.

## The whole mirror, addressable

`build/SOURCE.json` indexes all 20502 mirrored files and 211439297 bytes under one corpus
digest: sha256 over the sorted `path<TAB>sha256<LF>` lines of MANIFEST.json. `sandbox.py`
answers for that index over loopback:

| call | answer |
|---|---|
| `GET /source` | files, bytes, extension and top-level histograms, the corpus digest |
| `GET /source/<path>` | the bytes and sha256 recorded for one mirrored file |
| `GET /source/../MANIFEST.json` | 400: not a path under `source/` |
| a path not in the mirror | 404 |

The endpoint serves metadata, never content: `content_served` is false in every answer, and
the record is read from MANIFEST.json rather than from the file system. That is what "the
whole source is in the agent" means here - every file is addressable and pinned, and none of
it is executed.

## The catalogue it draws on

The 1.3.0 pass read the Finished Future Agentic Systems Catalog end to end: 29 files
and 1620649 bytes, release `e6e96069057739ac4fb552b7130b1878594c2f217d1e771980932969e6454a8b`, each file checked against the publisher
manifest (28 of 28 lines matched). It scanned every row of every family - 145 designs,
500 programmes, 702 evidence rows, 20 handoff records, 10 integration routes, 8 language
profiles, 29 source inventories, 6 examples and 2 schemas - and the five CSV exports
agree with the JSON row for row.

This agent cites 4 programme(s) (D00262, D00266, D00267, D00272) and 4 evidence row(s), 0 route(s) and 1
handoff record(s). `CATALOG.json` carries the rows, the hashes and the method;
`RESOURCES.md` explains each family, and `COMPONENT_GRAPH.svg` redraws the binding as a
diagram. The design remains a proposal - the catalogue status field says so - and no
verdict above is re-run here.

## The wash treatment

`WASH.json` applies the **Wash Consolidation Processing Plan** and the KerJEPA monograph to this agent.
It inventories the three source libraries (78 SCA components, 205 SCB components, 189 SLLM modules), records
what was selected, and binds every selection to a control, a gate and the evidence the source requires.

Nothing was executed. Every record is `PLANNED`, every disposition is null, and no gate has been evaluated;
the record names the blocker and the independent review it still needs. Selection is a level-1 candidate
relationship from vocabulary overlap, not equivalence, and not approval.

- 8 components selected of 472; 18 controls of 28,300; 198 source tasks of 298,600.
- 7 monograph anchors, cited as design context only.

Read [WASH.md](WASH.md) for the tables.
