# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash1 / EA-GAP09)

Run with `wash1/MASTER_PROMPT.md`. The step legend is the wash's own twelve steps; the
disposition of each step is fixed in `wash1/build_wash1.py` and visible in the ledger.

## Step legend

01. Decompose the control into atomic requirements
02. Establish the technical baseline
03. Specify interfaces and state transitions
04. Design the implementation change
05. Implement behind a controlled integration boundary
06. Instrument measurable evidence
07. Verify normal and boundary behavior
08. Exercise failure and adversarial modes
09. Apply security and integrity controls
10. Validate performance and capacity
11. Complete documentation, provenance, and operationalization
12. Conduct institutional acceptance and closeout

## Stage 0 — Preflight

1. Subject: this repository at version 1.1.0.
2. Wash: `C:\Users\russe\OneDrive\Desktop\wash1` — 120 packages; open read-only.
3. Copy each package to scratch, record its SHA-256 beside the original path.
4. Check: the wash folder is unchanged afterwards.

## Stage 1 — WL051 WL051_Spiking_Reservoir_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL051_Spiking_Reservoir_v1.0.0.zip`
- **Prompt/workflow source:** `WL051_Spiking_Reservoir_v1.0.0/SOURCE/spec_051.json` (inside the zip)
- **Integrity marker:** `interface_digest` `cae65437cddde3ca8d1cbcc34bdde0d401208f711626dbb06214bdd13fa42d83`; package sha256 `9d3dc602aace993840efab509f2a43a76e44860c64b356f056d8ccabd8c9a904`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 051` → `python -m wl_harness verify`
- **Why for this bot:** Produces transient high-dimensional representations of changing input.

1.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL051_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

1.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Spiking Reservoir**, Ground the requirement in the component role: Produces transient high-dimensional representations of changing input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Spiking Reservoir**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Spiking Reservoir**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Spiking Reservoir**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Spiking Reservoir**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Spiking Reservoir**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Spiking Reservoir**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Spiking Reservoir**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Spiking Reservoir**, Ground the requirement in the component role: Produces transient high-dimensional representations of changing input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Spiking Reservoir**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Spiking Reservoir**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.12 **C023 — Define state schema**  
   Requirement (wash text): For **Spiking Reservoir**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Spiking Reservoir**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Spiking Reservoir**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Spiking Reservoir**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.16 **C051 — Create threat model**  
   Requirement (wash text): For **Spiking Reservoir**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Spiking Reservoir**, Ground the requirement in the component role: Produces transient high-dimensional representations of changing input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

1.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Spiking Reservoir**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Stage 2 — WL052 WL052_Event_Driven_Input_Encoder_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL052_Event_Driven_Input_Encoder_v1.0.0.zip`
- **Prompt/workflow source:** `WL052_Event_Driven_Input_Encoder_v1.0.0/SOURCE/spec_052.json` (inside the zip)
- **Integrity marker:** `interface_digest` `3d0ffdffe5dcaa07fa7a570f8c5f2179081b8771ea0cd508cc1ec94d6e9bb29f`; package sha256 `330cb78dd1db57c188b98f31986102a7bb09b345ec9ed6fc2a8dc11639ead62b`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 052` → `python -m wl_harness verify`
- **Why for this bot:** Converts incoming events or text-state changes into temporal signals suitable for a reservoir.

2.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL052_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

2.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Ground the requirement in the component role: Converts incoming events or text-state changes into temporal signals suitable for a reservoir. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Ground the requirement in the component role: Converts incoming events or text-state changes into temporal signals suitable for a reservoir. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.12 **C023 — Define state schema**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Explicitly test these failure modes: state washout, runaway activity, timing drift, dead reservoir regions, non-causal replay. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Apply these security controls where applicable: rate limiting, event authenticity, timestamp validation, reservoir-state isolation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.16 **C051 — Create threat model**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Preserve these invariants: causal event ordering, bounded state decay, deterministic timebase semantics, reset/replay support. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Ground the requirement in the component role: Converts incoming events or text-state changes into temporal signals suitable for a reservoir. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

2.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Event-Driven Input Encoder**, Use event-driven encoders, liquid-state/spiking reservoirs, fading-memory dynamics, weightless readouts as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Stage 3 — WL064 WL064_Belief_State_Updater_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL064_Belief_State_Updater_v1.0.0.zip`
- **Prompt/workflow source:** `WL064_Belief_State_Updater_v1.0.0/SOURCE/spec_064.json` (inside the zip)
- **Integrity marker:** `interface_digest` `1ed3c8a9b7901353c183b751122521833f3d530adefe88e152c954e8a9bc0a6a`; package sha256 `d41cccd400759e2f7acb67f23943e2e1004b59678414a2d7a3e90cb6c9da50cd`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 064` → `python -m wl_harness verify`
- **Why for this bot:** Revises internal state based on prediction errors and evidence.

3.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL064_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

3.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Belief-State Updater**, Ground the requirement in the component role: Revises internal state based on prediction errors and evidence. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Belief-State Updater**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Belief-State Updater**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Belief-State Updater**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Belief-State Updater**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Belief-State Updater**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Belief-State Updater**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Belief-State Updater**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Belief-State Updater**, Ground the requirement in the component role: Revises internal state based on prediction errors and evidence. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Belief-State Updater**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Belief-State Updater**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.12 **C023 — Define state schema**  
   Requirement (wash text): For **Belief-State Updater**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Belief-State Updater**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Belief-State Updater**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Belief-State Updater**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.16 **C051 — Create threat model**  
   Requirement (wash text): For **Belief-State Updater**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Belief-State Updater**, Ground the requirement in the component role: Revises internal state based on prediction errors and evidence. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

3.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Belief-State Updater**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Stage 4 — WL065 WL065_Uncertainty_Representation_Layer_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL065_Uncertainty_Representation_Layer_v1.0.0.zip`
- **Prompt/workflow source:** `WL065_Uncertainty_Representation_Layer_v1.0.0/SOURCE/spec_065.json` (inside the zip)
- **Integrity marker:** `interface_digest` `05510c4d30c98ce4c7173bf7d003f83f84ffd270af5014ca9786c25008d0d3a2`; package sha256 `2d2fe70f32801e4e00796968c3c4988a6ec5b1525125123133422e6fbf20c77b`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 065` → `python -m wl_harness verify`
- **Why for this bot:** Explicitly records ambiguity rather than hiding uncertainty inside token probabilities.

4.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL065_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

4.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Ground the requirement in the component role: Explicitly records ambiguity rather than hiding uncertainty inside token probabilities. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Ground the requirement in the component role: Explicitly records ambiguity rather than hiding uncertainty inside token probabilities. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.12 **C023 — Define state schema**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Explicitly test these failure modes: identity conflation, self/world leakage, stale state, contradictory belief branches, unbounded uncertainty. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Apply these security controls where applicable: state namespace isolation, source trust labels, mutation authorization, audit trails. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.16 **C051 — Create threat model**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Preserve these invariants: self/world separation, entity identity persistence, versioned beliefs, explicit unknown state, monotonic provenance. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Ground the requirement in the component role: Explicitly records ambiguity rather than hiding uncertainty inside token probabilities. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

4.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Uncertainty Representation Layer**, Use explicit world/self/entity/relationship/belief state with uncertainty annotations as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Stage 5 — WL088 WL088_Attention_Switching_Mechanism_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL088_Attention_Switching_Mechanism_v1.0.0.zip`
- **Prompt/workflow source:** `WL088_Attention_Switching_Mechanism_v1.0.0/SOURCE/spec_088.json` (inside the zip)
- **Integrity marker:** `interface_digest` `951a9a425657acc30153488142242c8778551c3dbcbdea00530d676893473769`; package sha256 `0ba6254418a3c994d202f295434209830e9d83840989cefe96631db8fc9a438a`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 088` → `python -m wl_harness verify`
- **Why for this bot:** Arbitrates between internal deliberation and external input.

5.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL088_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

5.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Attention Switching Mechanism**, Ground the requirement in the component role: Arbitrates between internal deliberation and external input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Attention Switching Mechanism**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Attention Switching Mechanism**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Attention Switching Mechanism**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Attention Switching Mechanism**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Attention Switching Mechanism**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Attention Switching Mechanism**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Attention Switching Mechanism**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Attention Switching Mechanism**, Ground the requirement in the component role: Arbitrates between internal deliberation and external input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Attention Switching Mechanism**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Attention Switching Mechanism**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.12 **C023 — Define state schema**  
   Requirement (wash text): For **Attention Switching Mechanism**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Attention Switching Mechanism**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Attention Switching Mechanism**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Attention Switching Mechanism**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.16 **C051 — Create threat model**  
   Requirement (wash text): For **Attention Switching Mechanism**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Attention Switching Mechanism**, Ground the requirement in the component role: Arbitrates between internal deliberation and external input. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

5.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Attention Switching Mechanism**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Stage 6 — WL089 WL089_Salience_Estimator_v1.0.0

- **Package:** `C:\Users\russe\OneDrive\Desktop\wash1\WL089_Salience_Estimator_v1.0.0.zip`
- **Prompt/workflow source:** `WL089_Salience_Estimator_v1.0.0/SOURCE/spec_089.json` (inside the zip)
- **Integrity marker:** `interface_digest` `2ef38e1efa4074172a5a31d887a440fd9653fb82b8a38574ab1624ce9b43900b`; package sha256 `86765c89f4f1df46992cb0b9136ac59d6f64c20f863b515dd20de4ba427813c9`
- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component 089` → `python -m wl_harness verify`
- **Why for this bot:** Determines which facts, events, uncertainties, or goals deserve processing.

6.0 Run the baseline; save the raw output to `wash1/PACKAGE_WL089_BASELINE.txt`.
      Gate: output matches the shipped summary or the difference is logged.

6.1 **C001 — Define the component charter**  
   Requirement (wash text): For **Salience Estimator**, Ground the requirement in the component role: Determines which facts, events, uncertainties, or goals deserve processing. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C001.01 … C001.12 (12 tasks, in order)

   - **C001.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C001.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C001.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C001.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C001.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C001.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C001.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C001.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C001.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C001.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C001.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C001.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.2 **C002 — Establish the non-LLM boundary**  
   Requirement (wash text): For **Salience Estimator**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C002.01 … C002.12 (12 tasks, in order)

   - **C002.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C002.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C002.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C002.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C002.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C002.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C002.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C002.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C002.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C002.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C002.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C002.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.3 **C005 — Define decision rights**  
   Requirement (wash text): For **Salience Estimator**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** negative-test evidence with expected failure codes; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C005.01 … C005.12 (12 tasks, in order)

   - **C005.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C005.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C005.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C005.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C005.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C005.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C005.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C005.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C005.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C005.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C005.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C005.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.4 **C006 — Establish change-control gates**  
   Requirement (wash text): For **Salience Estimator**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** signed configuration/checkpoint plus checksum manifest; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C006.01 … C006.12 (12 tasks, in order)

   - **C006.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C006.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C006.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C006.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C006.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C006.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C006.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C006.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C006.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C006.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C006.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C006.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.5 **C008 — Define prohibited behavior**  
   Requirement (wash text): For **Salience Estimator**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C008.01 … C008.12 (12 tasks, in order)

   - **C008.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C008.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C008.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C008.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C008.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C008.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C008.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C008.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C008.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C008.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C008.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C008.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.6 **C009 — Establish traceability requirements**  
   Requirement (wash text): For **Salience Estimator**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** operational runbook with recovery verification; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C009.01 … C009.12 (12 tasks, in order)

   - **C009.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C009.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C009.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C009.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C009.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C009.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C009.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C009.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C009.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C009.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C009.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C009.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.7 **C011 — Specify primary functional contract**  
   Requirement (wash text): For **Salience Estimator**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C011.01 … C011.12 (12 tasks, in order)

   - **C011.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C011.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C011.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C011.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C011.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C011.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C011.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C011.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C011.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C011.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C011.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C011.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.8 **C012 — Define typed inputs**  
   Requirement (wash text): For **Salience Estimator**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C012.01 … C012.12 (12 tasks, in order)

   - **C012.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C012.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C012.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C012.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C012.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C012.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C012.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C012.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C012.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C012.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C012.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C012.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.9 **C013 — Define typed outputs**  
   Requirement (wash text): For **Salience Estimator**, Ground the requirement in the component role: Determines which facts, events, uncertainties, or goals deserve processing. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C013.01 … C013.12 (12 tasks, in order)

   - **C013.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C013.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C013.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C013.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C013.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C013.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C013.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C013.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C013.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C013.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C013.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C013.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.10 **C018 — Specify deterministic behavior requirements**  
   Requirement (wash text): For **Salience Estimator**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C018.01 … C018.12 (12 tasks, in order)

   - **C018.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C018.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C018.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C018.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C018.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C018.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C018.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C018.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C018.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C018.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C018.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C018.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.11 **C020 — Freeze versioned interface contract**  
   Requirement (wash text): For **Salience Estimator**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** release evidence package reproducible from source; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C020.01 … C020.12 (12 tasks, in order)

   - **C020.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C020.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C020.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C020.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C020.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C020.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C020.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C020.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C020.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C020.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C020.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C020.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.12 **C023 — Define state schema**  
   Requirement (wash text): For **Salience Estimator**, Explicitly test these failure modes: attention lock, starvation, simulation/fact conflation, broadcast storms, stale activation. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C023.01 … C023.12 (12 tasks, in order)

   - **C023.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C023.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C023.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C023.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C023.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C023.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C023.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C023.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C023.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C023.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C023.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C023.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.13 **C033 — Define update procedure**  
   Requirement (wash text): For **Salience Estimator**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** reference implementation and golden-vector corpus; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C033.01 … C033.12 (12 tasks, in order)

   - **C033.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C033.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C033.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C033.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C033.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C033.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C033.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C033.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C033.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C033.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C033.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C033.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.14 **C038 — Specify deterministic replay semantics**  
   Requirement (wash text): For **Salience Estimator**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** repeatable test script with pass/fail threshold; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C038.01 … C038.12 (12 tasks, in order)

   - **C038.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C038.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C038.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C038.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C038.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C038.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C038.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C038.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C038.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C038.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C038.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C038.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.15 **C042 — Define admissible adaptation operations**  
   Requirement (wash text): For **Salience Estimator**, Apply these security controls where applicable: priority ceilings, isolation domains, trusted-source tagging, preemption audit logs. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C042.01 … C042.12 (12 tasks, in order)

   - **C042.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C042.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C042.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C042.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C042.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C042.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C042.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C042.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C042.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C042.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C042.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C042.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.16 **C051 — Create threat model**  
   Requirement (wash text): For **Salience Estimator**, Preserve these invariants: bounded activation set, factual/simulated state separation, preemption semantics, traceable broadcast recipients. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** approved requirements record and traceability entry; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C051.01 … C051.12 (12 tasks, in order)

   - **C051.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C051.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C051.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C051.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C051.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C051.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C051.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C051.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C051.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C051.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C051.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C051.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.17 **C067 — Create compatibility tests**  
   Requirement (wash text): For **Salience Estimator**, Ground the requirement in the component role: Determines which facts, events, uncertainties, or goals deserve processing. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** architecture decision record documenting alternatives and rationale; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C067.01 … C067.12 (12 tasks, in order)

   - **C067.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C067.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C067.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C067.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C067.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C067.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C067.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C067.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C067.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C067.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C067.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C067.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

6.18 **C092 — Write interface specification**  
   Requirement (wash text): For **Salience Estimator**, Use explicit inner/outer attention, salience, workspace competition/broadcast, dialogue and imagination state as the reference substrate. Document inputs, state transitions, outputs, limits, and error behavior at implementation level; assign a testable requirement identifier and owner. **Acceptance evidence:** machine-readable schema plus conformance test; review must show the requirement is measurable, reproducible, and does not introduce a hidden Transformer/LLM dependency.  
   Tasks: C092.01 … C092.12 (12 tasks, in order)

   - **C092.01** (step 01, Decompose the control into atomic requirements) — gate: every requirement is singular, testable, traceable, non-contradictory, and linked to an explicit verification method.
   - **C092.02** (step 02, Establish the technical baseline) — gate: the observed baseline is reproducible and every dependency is classified as required, replaceable, prohibited, or out-of-scope.
   - **C092.03** (step 03, Specify interfaces and state transitions) — gate: independent conformance tests can be generated from the specification without undocumented assumptions.
   - **C092.04** (step 04, Design the implementation change) — gate: every design choice traces to a requirement and the deployment path remains non-LLM/non-dense-weight.
   - **C092.05** (step 05, Implement behind a controlled integration boundary) — gate: build, lint, static analysis, local verification, enable/disable, migration, and rollback all succeed predictably.
   - **C092.06** (step 06, Instrument measurable evidence) — gate: runtime behavior and acceptance metrics can be proven from recorded evidence without manual inference.
   - **C092.07** (step 07, Verify normal and boundary behavior) — gate: all mandatory acceptance thresholds pass reproducibly in a clean environment and failures are diagnosable.
   - **C092.08** (step 08, Exercise failure and adversarial modes) — gate: no tested failure creates silent corruption, uncontrolled recursion, undefined state, or unbounded resource growth.
   - **C092.09** (step 09, Apply security and integrity controls) — gate: negative authorization and abuse cases pass and all residual risks have accountable owners and dispositions.
   - **C092.10** (step 10, Validate performance and capacity) — gate: published performance envelopes are reproducible and resource ceilings are technically enforced rather than advisory.
   - **C092.11** (step 11, Complete documentation, provenance, and operationalization) — gate: an independent engineer can reproduce build, configuration, validation, deployment, rollback, and recovery from repository evidence alone.
   - **C092.12** (step 12, Conduct institutional acceptance and closeout) — gate: the accountable authority records PASS or an explicitly governed accepted exception, with immutable evidence references.

   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.

## Final stage — Integration review

1. Every task row names an artifact and a command or a named human act.
2. No control closes while one of its tasks is FAIL; BLOCKED names the missing act.
3. The subject suite still passes after the record is added.
4. Emit `WASH1_VERDICT.md`; keep the engineering-conformance boundary.
