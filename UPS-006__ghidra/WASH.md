# The wash treatment - UPS-006

Subject **Ghidra** (UPS-006), version 1.5.0, bound 2026-11-29T00:00:00Z.

This record applies the **Wash Consolidation Processing Plan** and the **KerJEPA monograph** to this agent.
It inventories the three source libraries, selects a candidate worklist, and stops there: no task was executed,
no evidence was collected, and no gate has a disposition.

## What was applied

| artifact | role | pages | sha256 |
|---|---|---|---|
| Wash Consolidation Processing Plan | treatment, invariants, data model | 34 | `34c6738584ecb85841fc197b640e05f374dc8967a13c438dfacec9bf69905af5` |
| Geometric Diffusion of Multi-Agent Large Language Models via KerJEPA | design context | 81 | `419a6c38a78ef6b6511521b612b0ffdad68c2c77b3b2d21a97c26cb3b67d9d8f` |

## Source libraries

| family | release | files | bytes | components | controls | tasks | digest |
|---|---|---|---|---|---|---|---|
| Sentience Candidate Architecture - 78 components | 2.0.0 | 78 | 1590200752 | 78 | 7800 | 93600 | `c7b2b9d13db35342` |
| Synthetic Sentience - 205 components | 3.0.0 | 205 | 3058488682 | 205 | 20500 | 205000 | `6ed2278434e63e02` |
| SLLM Cognitive Fabric - separate modules | 3.1.0 | 189 | 6154372 | 189 | 0 | 0 | `48bf7e7679aad0cc` |

## Selected sources

| family | id | title | score | matched |
|---|---|---|---|---|
| sca | 75 | Behavior versus Architecture Separation Tests | 1.655 | surface, adversarial, mechanism |
| sca | 03 | Physical or Virtual Embodiment System | 0.995 | environment, capability, constraint |
| sca | 73 | Ablation Testing Framework | 0.957 | component, them, evaluation |
| scb | SSC-085 | Working Memory | 0.518 | working, memory |
| scb | SSC-048 | Latent Distance / Energy Function | 0.495 | distance, model |
| scb | SSC-115 | Action Execution Interface | 0.463 | action, loop |
| sllm | 125 | Memory Forgetting Compression Policy | 0.785 | forgetting, policy, memory |
| sllm | 100 | Policy Evaluation Engine | 0.572 | evaluation, policy |

## Worklist

| occurrence | control | tasks | gate | status |
|---|---|---|---|---|
| UPS-006-W001 | 75-CTRL-036 Control 036 | 036.01..036.12 | Mechanism evidence shall show how `behavioral transcripts, architecture probes, baseline m | PLANNED |
| UPS-006-W002 | 75-CTRL-077 Control 077 | 077.01..077.12 | Test evidence must include cases that could disconfirm the claimed `Anti-anthropomorphism  | PLANNED |
| UPS-006-W003 | 75-CTRL-083 Control 083 | 083.01..083.12 | Release artifacts shall identify the exact implementation and configuration responsible fo | PLANNED |
| UPS-006-W004 | 03-CTRL-036 Control 036 | 036.01..036.12 | Mechanism evidence shall show how `environment telemetry, body/agent state, actuator statu | PLANNED |
| UPS-006-W005 | 03-CTRL-077 Control 077 | 077.01..077.12 | Test evidence must include cases that could disconfirm the claimed `Chalmers; embodied cog | PLANNED |
| UPS-006-W006 | 03-CTRL-083 Control 083 | 083.01..083.12 | Release artifacts shall identify the exact implementation and configuration responsible fo | PLANNED |
| UPS-006-W007 | 73-CTRL-036 Control 036 | 036.01..036.12 | Mechanism evidence shall show how `system build, feature flags, evaluation suites, baselin | PLANNED |
| UPS-006-W008 | 73-CTRL-077 Control 077 | 077.01..077.12 | Test evidence must include cases that could disconfirm the claimed `Scientific falsificati | PLANNED |
| UPS-006-W009 | 73-CTRL-083 Control 083 | 083.01..083.12 | Release artifacts shall identify the exact implementation and configuration responsible fo | PLANNED |
| UPS-006-W010 | SSC-085-CTRL-043 Memory coupling | 01..10 | Memory coupling | PLANNED |
| UPS-006-W011 | SSC-085-CTRL-074 Data/model lineage | 01..10 | Data/model lineage | PLANNED |
| UPS-006-W012 | SSC-085-CTRL-061 Unit-test coverage | 01..10 | Unit-test coverage | PLANNED |
| UPS-006-W013 | SSC-048-CTRL-043 Memory coupling | 01..10 | Memory coupling | PLANNED |
| UPS-006-W014 | SSC-048-CTRL-074 Data/model lineage | 01..10 | Data/model lineage | PLANNED |
| UPS-006-W015 | SSC-048-CTRL-061 Unit-test coverage | 01..10 | Unit-test coverage | PLANNED |
| UPS-006-W016 | SSC-115-CTRL-043 Memory coupling | 01..10 | Memory coupling | PLANNED |
| UPS-006-W017 | SSC-115-CTRL-074 Data/model lineage | 01..10 | Data/model lineage | PLANNED |
| UPS-006-W018 | SSC-115-CTRL-061 Unit-test coverage | 01..10 | Unit-test coverage | PLANNED |
| UPS-006-W019 | 125-PKG standalone package baseline | pytest -q | package regression test passes in an isolated environment | PLANNED |
| UPS-006-W020 | 100-PKG standalone package baseline | pytest -q | package regression test passes in an isolated environment | PLANNED |

## Monograph anchors

| section | title | page | use |
|---|---|---|---|
| 1.4 | Formal Definition of a Multi-Agent Geometrically Diffused LLM | 3 (pdf 16) | the formal object this wash borrows when it speaks of a diffused multi-agent ensemble |
| 6.1 | Why MMD Dominates KSD in High-Dimensional Multi-Agent Swarms | 22 (pdf 35) | the monograph argument that MMD, not KSD, is the signal a high-dimensional swarm can measure |
| 14.2 | Complete Taxonomy of Multi-Agent Geometric Failure Modes | 47 (pdf 60) | the failure taxonomy a reviewer can use when a gate fails, cited as context only |
| 15.1 | Plate 14 Master Evidence Governance Ledger | 49 (pdf 62) | the ledger shape this treatment copies: source, gate, evidence, reviewer, disposition |
| 15.2 | Twelve-Stage Falsifiable Empirical Verification Protocol | 49 (pdf 62) | the twelve-stage protocol this treatment does not execute |
| 2.1 | From Epps-Pulley and SIGReg to Sliced Kernel Discrepancies | 6 (pdf 19) | representation geometry cited as context only |
| 3.1 | The Multi-Agent Consensus-Diffusion Objective | 10 (pdf 23) | consensus-diffusion dynamics cited as design context; no conformance is claimed |

## Coverage

- components: 8 selected of 472
- controls: 18 selected of 28,300
- source tasks inside the selected controls: 198 of 298,600
- a candidate selection is a starting worklist, not proof of applicability coverage.

## What this cannot say

- No source task was executed. Work status is PLANNED for every record and no source disposition exists.
- No evidence was collected and no gate was evaluated; the blocker names what is missing.
- Selection is a level-1 candidate relationship computed from vocabulary overlap; it is not equivalence and not approval.
- The catalogue record (CATALOG.json) is unchanged by this pass; the wash reads the three libraries named above.
- The monograph is cited for design context only. No claim of conformance, sentience or consciousness is made.
- An independent reviewer must accept any scope reduction, equivalence or closure before a disposition exists.
- Scope B, the full-corpus applicability assessment, was not attempted and is not claimed.
