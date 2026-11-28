# WORKFLOW SERIES — atari-ghidra-agent v1.1.0

Run with `wash/MASTER_PROMPT.md`. Each control names the wash file, the control, the ten
task IDs in order, and the anchor that carries the authoritative requirement, evidence and
pass condition. Dispositions and evidence are in `SERIES_LEDGER.csv`.

## Stage 0 — Preflight

1. Subject: this repository at version 1.1.0; record `git`-less inventory by running `python verify.py`.
2. Wash: `C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip` (v3.0.1, 205 components, 205,000 tasks); open read-only, modify nothing.
3. For each selected component, record the component hash from `wash/controls.json` and the
   selected control count before reading any task.
4. Check: the wash folder is unchanged afterwards (file count and sizes).

## Stage 1 — SSC-113 Tool-Observation Interface

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip`
- **Prompt/workflow source:** `113_Tool-Observation_Interface.md`
- **Baseline:** none — prompt package; record the component hash and selected controls
- **Family:** Sensorimotor / Tool-Action Loop

1.1 **SSC-113-CTRL-021 — Canonical input contract**  
   Domain: 03. Interfaces, Contracts, and Cross-Component Integration  
   Tasks: SSC-113-CTRL-021-TASK-01 … SSC-113-CTRL-021-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-113-ctrl-021-task-01` in `113_Tool-Observation_Interface.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Publish a machine-readable schema for all Tool-Observation Interface inputs, including range checks, tensor/graph dimensions, enumerations, units, frame identifiers, provenance fields, and cryptographic integrity fields where warranted. For **Tool-Observation Interface**, treat the following as first-class technical concerns: unauthorized action, action/result mismatch, tool spoofing, stale observations, double execution, hidden side effects, and feedback-loop escalation.  
   Pass condition: all contracts validate under compatible versions, incompatible semantic changes fail predictably, concurrency/backpressure tests preserve invariants, and least-privilege access is enforced.

   - SSC-113-CTRL-021-TASK-01 — Interface requirement decomposition
   - SSC-113-CTRL-021-TASK-02 — Contract and protocol specification
   - SSC-113-CTRL-021-TASK-03 — Boundary validation implementation
   - SSC-113-CTRL-021-TASK-04 — Compatibility and version negotiation
   - SSC-113-CTRL-021-TASK-05 — Dependency failure handling
   - SSC-113-CTRL-021-TASK-06 — Contract test suite
   - SSC-113-CTRL-021-TASK-07 — Integration and end-to-end validation
   - SSC-113-CTRL-021-TASK-08 — Security and authorization review
   - SSC-113-CTRL-021-TASK-09 — Interface observability and SLOs
   - SSC-113-CTRL-021-TASK-10 — Documentation, evidence, and acceptance

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

1.2 **SSC-113-CTRL-022 — Canonical output contract**  
   Domain: 03. Interfaces, Contracts, and Cross-Component Integration  
   Tasks: SSC-113-CTRL-022-TASK-01 … SSC-113-CTRL-022-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-113-ctrl-022-task-01` in `113_Tool-Observation_Interface.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Publish a machine-readable schema for all Tool-Observation Interface outputs. Require explicit status, confidence, provenance, model/configuration version, timestamp, and failure/degradation indicators in addition to the primary payload. For **Tool-Observation Interface**, treat the following as first-class technical concerns: unauthorized action, action/result mismatch, tool spoofing, stale observations, double execution, hidden side effects, and feedback-loop escalation.  
   Pass condition: all contracts validate under compatible versions, incompatible semantic changes fail predictably, concurrency/backpressure tests preserve invariants, and least-privilege access is enforced.

   - SSC-113-CTRL-022-TASK-01 — Interface requirement decomposition
   - SSC-113-CTRL-022-TASK-02 — Contract and protocol specification
   - SSC-113-CTRL-022-TASK-03 — Boundary validation implementation
   - SSC-113-CTRL-022-TASK-04 — Compatibility and version negotiation
   - SSC-113-CTRL-022-TASK-05 — Dependency failure handling
   - SSC-113-CTRL-022-TASK-06 — Contract test suite
   - SSC-113-CTRL-022-TASK-07 — Integration and end-to-end validation
   - SSC-113-CTRL-022-TASK-08 — Security and authorization review
   - SSC-113-CTRL-022-TASK-09 — Interface observability and SLOs
   - SSC-113-CTRL-022-TASK-10 — Documentation, evidence, and acceptance

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

1.3 **SSC-113-CTRL-058 — Integrity checking**  
   Domain: 06. Safety, Security, Failure Containment, and Boundary Enforcement  
   Tasks: SSC-113-CTRL-058-TASK-01 … SSC-113-CTRL-058-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-113-ctrl-058-task-01` in `113_Tool-Observation_Interface.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Use hashes/signatures/version checks for model artifacts, configuration, schemas, critical checkpoints, and benchmark fixtures where warranted. Detect and quarantine inconsistent or tampered state. For **Tool-Observation Interface**, treat the following as first-class technical concerns: unauthorized action, action/result mismatch, tool spoofing, stale observations, double execution, hidden side effects, and feedback-loop escalation.  
   Pass condition: identified high/critical threats have mitigations or approved residual-risk treatment, untrusted inputs cannot bypass authority boundaries, and failure defaults are safe and observable.

   - SSC-113-CTRL-058-TASK-01 — Threat and hazard model
   - SSC-113-CTRL-058-TASK-02 — Trust-boundary and privilege design
   - SSC-113-CTRL-058-TASK-03 — Input and state hardening
   - SSC-113-CTRL-058-TASK-04 — Containment and safe-state behavior
   - SSC-113-CTRL-058-TASK-05 — Abuse and misuse testing
   - SSC-113-CTRL-058-TASK-06 — Fault-injection campaign
   - SSC-113-CTRL-058-TASK-07 — Security telemetry and detection
   - SSC-113-CTRL-058-TASK-08 — Incident response integration
   - SSC-113-CTRL-058-TASK-09 — Independent security/safety review
   - SSC-113-CTRL-058-TASK-10 — Release safety gate

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

## Stage 2 — SSC-124 Cross-Module Messaging Protocol

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip`
- **Prompt/workflow source:** `124_Cross-Module_Messaging_Protocol.md`
- **Baseline:** none — prompt package; record the component hash and selected controls
- **Family:** Distributed / Thousand-Brains-Style Cognition

2.1 **SSC-124-CTRL-017 — State-transition contract**  
   Domain: 02. Formal State Model, Semantics, and Invariants  
   Tasks: SSC-124-CTRL-017-TASK-01 … SSC-124-CTRL-017-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-124-ctrl-017-task-01` in `124_Cross-Module_Messaging_Protocol.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Specify legal state transitions, transition preconditions, postconditions, and forbidden transitions. Where the source architecture implies dynamics, express the reference relation as weighted consensus or Bayesian/model-averaging formulations with explicit calibration and independence assumptions and document every approximation. For **Cross-Module Messaging Protocol**, treat the following as first-class technical concerns: groupthink, correlated-error amplification, dominant-module capture, message storms, deadlock, hidden dissent, and inconsistent local frames.  
   Pass condition: schemas and invariants are executable or testable, all legal/illegal transitions have deterministic semantics, uncertainty is represented explicitly, and recovery preserves provenance.

   - SSC-124-CTRL-017-TASK-01 — Formal requirement extraction
   - SSC-124-CTRL-017-TASK-02 — Machine-readable schema definition
   - SSC-124-CTRL-017-TASK-03 — Invariant and transition specification
   - SSC-124-CTRL-017-TASK-04 — Uncertainty and provenance semantics
   - SSC-124-CTRL-017-TASK-05 — Reference implementation and fixtures
   - SSC-124-CTRL-017-TASK-06 — Property and invariant testing
   - SSC-124-CTRL-017-TASK-07 — Migration and compatibility testing
   - SSC-124-CTRL-017-TASK-08 — Corruption and recovery validation
   - SSC-124-CTRL-017-TASK-09 — State observability and diagnostics
   - SSC-124-CTRL-017-TASK-10 — Technical signoff and baseline freeze

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

2.2 **SSC-124-CTRL-027 — Authorization boundary**  
   Domain: 03. Interfaces, Contracts, and Cross-Component Integration  
   Tasks: SSC-124-CTRL-027-TASK-01 … SSC-124-CTRL-027-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-124-ctrl-027-task-01` in `124_Cross-Module_Messaging_Protocol.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Map every interface to least-privilege roles and capabilities. Read, infer, mutate, execute, train, administer, and export privileges must be independently grantable and auditable. For **Cross-Module Messaging Protocol**, treat the following as first-class technical concerns: groupthink, correlated-error amplification, dominant-module capture, message storms, deadlock, hidden dissent, and inconsistent local frames.  
   Pass condition: all contracts validate under compatible versions, incompatible semantic changes fail predictably, concurrency/backpressure tests preserve invariants, and least-privilege access is enforced.

   - SSC-124-CTRL-027-TASK-01 — Interface requirement decomposition
   - SSC-124-CTRL-027-TASK-02 — Contract and protocol specification
   - SSC-124-CTRL-027-TASK-03 — Boundary validation implementation
   - SSC-124-CTRL-027-TASK-04 — Compatibility and version negotiation
   - SSC-124-CTRL-027-TASK-05 — Dependency failure handling
   - SSC-124-CTRL-027-TASK-06 — Contract test suite
   - SSC-124-CTRL-027-TASK-07 — Integration and end-to-end validation
   - SSC-124-CTRL-027-TASK-08 — Security and authorization review
   - SSC-124-CTRL-027-TASK-09 — Interface observability and SLOs
   - SSC-124-CTRL-027-TASK-10 — Documentation, evidence, and acceptance

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

2.3 **SSC-124-CTRL-030 — Contract conformance suite**  
   Domain: 03. Interfaces, Contracts, and Cross-Component Integration  
   Tasks: SSC-124-CTRL-030-TASK-01 … SSC-124-CTRL-030-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-124-ctrl-030-task-01` in `124_Cross-Module_Messaging_Protocol.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Provide producer/consumer contract tests, schema fuzzing, compatibility fixtures, and cross-version test matrices. A dependent component upgrade shall not be accepted without automated conformance evidence. For **Cross-Module Messaging Protocol**, treat the following as first-class technical concerns: groupthink, correlated-error amplification, dominant-module capture, message storms, deadlock, hidden dissent, and inconsistent local frames.  
   Pass condition: all contracts validate under compatible versions, incompatible semantic changes fail predictably, concurrency/backpressure tests preserve invariants, and least-privilege access is enforced.

   - SSC-124-CTRL-030-TASK-01 — Interface requirement decomposition
   - SSC-124-CTRL-030-TASK-02 — Contract and protocol specification
   - SSC-124-CTRL-030-TASK-03 — Boundary validation implementation
   - SSC-124-CTRL-030-TASK-04 — Compatibility and version negotiation
   - SSC-124-CTRL-030-TASK-05 — Dependency failure handling
   - SSC-124-CTRL-030-TASK-06 — Contract test suite
   - SSC-124-CTRL-030-TASK-07 — Integration and end-to-end validation
   - SSC-124-CTRL-030-TASK-08 — Security and authorization review
   - SSC-124-CTRL-030-TASK-09 — Interface observability and SLOs
   - SSC-124-CTRL-030-TASK-10 — Documentation, evidence, and acceptance

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

## Stage 3 — SSC-141 Uncertainty Self-Assessment

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip`
- **Prompt/workflow source:** `141_Uncertainty_Self-Assessment.md`
- **Baseline:** none — prompt package; record the component hash and selected controls
- **Family:** Metacognition and Self-Correction

3.1 **SSC-141-CTRL-015 — Uncertainty representation**  
   Domain: 02. Formal State Model, Semantics, and Invariants  
   Tasks: SSC-141-CTRL-015-TASK-01 … SSC-141-CTRL-015-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-141-ctrl-015-task-01` in `141_Uncertainty_Self-Assessment.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Select an uncertainty formalism appropriate to Uncertainty Self-Assessment—probability distributions, covariance, ensembles, conformal intervals, evidential scores, or bounded sets—and define how uncertainty composes through transformations and downstream calls. For **Uncertainty Self-Assessment**, treat the following as first-class technical concerns: self-confirming correction loops, confidence theater, evidence tampering, infinite reflection, false contradiction, and unsafe autonomous self-modification.  
   Pass condition: schemas and invariants are executable or testable, all legal/illegal transitions have deterministic semantics, uncertainty is represented explicitly, and recovery preserves provenance.

   - SSC-141-CTRL-015-TASK-01 — Formal requirement extraction
   - SSC-141-CTRL-015-TASK-02 — Machine-readable schema definition
   - SSC-141-CTRL-015-TASK-03 — Invariant and transition specification
   - SSC-141-CTRL-015-TASK-04 — Uncertainty and provenance semantics
   - SSC-141-CTRL-015-TASK-05 — Reference implementation and fixtures
   - SSC-141-CTRL-015-TASK-06 — Property and invariant testing
   - SSC-141-CTRL-015-TASK-07 — Migration and compatibility testing
   - SSC-141-CTRL-015-TASK-08 — Corruption and recovery validation
   - SSC-141-CTRL-015-TASK-09 — State observability and diagnostics
   - SSC-141-CTRL-015-TASK-10 — Technical signoff and baseline freeze

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

3.2 **SSC-141-CTRL-052 — Untrusted-input handling**  
   Domain: 06. Safety, Security, Failure Containment, and Boundary Enforcement  
   Tasks: SSC-141-CTRL-052-TASK-01 … SSC-141-CTRL-052-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-141-ctrl-052-task-01` in `141_Uncertainty_Self-Assessment.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Treat external text, files, sensor/tool outputs, retrieved memory, and peer-module messages as potentially malformed or adversarial. Validate structure, provenance, size, encoding, and authorization before use. For **Uncertainty Self-Assessment**, treat the following as first-class technical concerns: self-confirming correction loops, confidence theater, evidence tampering, infinite reflection, false contradiction, and unsafe autonomous self-modification.  
   Pass condition: identified high/critical threats have mitigations or approved residual-risk treatment, untrusted inputs cannot bypass authority boundaries, and failure defaults are safe and observable.

   - SSC-141-CTRL-052-TASK-01 — Threat and hazard model
   - SSC-141-CTRL-052-TASK-02 — Trust-boundary and privilege design
   - SSC-141-CTRL-052-TASK-03 — Input and state hardening
   - SSC-141-CTRL-052-TASK-04 — Containment and safe-state behavior
   - SSC-141-CTRL-052-TASK-05 — Abuse and misuse testing
   - SSC-141-CTRL-052-TASK-06 — Fault-injection campaign
   - SSC-141-CTRL-052-TASK-07 — Security telemetry and detection
   - SSC-141-CTRL-052-TASK-08 — Incident response integration
   - SSC-141-CTRL-052-TASK-09 — Independent security/safety review
   - SSC-141-CTRL-052-TASK-10 — Release safety gate

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

3.3 **SSC-141-CTRL-007 — Institutional risk classification**  
   Domain: 01. Institutional Charter, Scope, and Accountability  
   Tasks: SSC-141-CTRL-007-TASK-01 … SSC-141-CTRL-007-TASK-10 (10 tasks, in order)  
   Acceptance evidence (wash text): anchor `#ssc-141-ctrl-007-task-01` in `141_Uncertainty_Self-Assessment.md` — Requirement, Required evidence and Pass condition are authoritative.  
   Requirement: Classify Uncertainty Self-Assessment by operational criticality, autonomy impact, data sensitivity, safety relevance, and model-risk tier. Link the classification to mandatory review depth, testing rigor, access control, and release approval. For **Uncertainty Self-Assessment**, treat the following as first-class technical concerns: self-confirming correction loops, confidence theater, evidence tampering, infinite reflection, false contradiction, and unsafe autonomous self-modification.  
   Pass condition: the governance artifacts are approved, version-linked to the implementation, contain no unresolved critical ownership/scope ambiguity, and define explicit escalation and waiver authority.

   - SSC-141-CTRL-007-TASK-01 — Requirement decomposition and traceability
   - SSC-141-CTRL-007-TASK-02 — Governance and responsibility assignment
   - SSC-141-CTRL-007-TASK-03 — Scope, assumptions, and dependency analysis
   - SSC-141-CTRL-007-TASK-04 — Institutional design artifact
   - SSC-141-CTRL-007-TASK-05 — Risk and failure-mode analysis
   - SSC-141-CTRL-007-TASK-06 — Control implementation
   - SSC-141-CTRL-007-TASK-07 — Verification and negative testing
   - SSC-141-CTRL-007-TASK-08 — Evidence and provenance capture
   - SSC-141-CTRL-007-TASK-09 — Independent review and remediation
   - SSC-141-CTRL-007-TASK-10 — Closure and release disposition

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.

## Final stage — Integration review

1. Every task row in `SERIES_LEDGER.csv` names an artifact and a command or a human act.
2. No control closes while one of its tasks is FAIL; BLOCKED items name the missing act.
3. The subject's own suite still passes after the wash record is added.
4. Emit `WASH_VERDICT.md`; keep the interpretation boundary: engineering conformance only.
