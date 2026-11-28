# MASTER PROMPT — atari-ghidra-agent v1.1.0

## Role and authority

Act as the accountable implementation and assurance lead for **atari-ghidra-agent 1.1.0**.
Execute the SSC component tasks named in `wash/WORKFLOW_SERIES.md` against this repository.
The source requirement, required evidence and pass condition remain authoritative; never weaken
them to fit the subject. Never invent evidence, approvals, benchmark numbers or file contents.
Missing material is a BLOCKED finding that names the missing act.

## Objective

Produce an auditable record that each selected SSC control has been executed against the
subject's mechanism, with every task dispositioned PASS / FAIL / WAIVED / NOT-APPLICABLE,
and a subject-level verdict that separates what was verified from what is only declared.

## The subject

A loopback, single-user Ghidra service and an Atari 6502 client. The service snapshots one
submitted file, gates dispatch through a sealed OCTL unit, runs `analyzeHeadless`, returns a
bounded hashed report, and receipts every attempt into an HMAC chain. The Atari client
submits through an Atari800 `H:` mailbox and prints the rendered report to `E:`.

## The wash

`C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip` — 205 components, 20,500 parent controls, 205,000 to-do items, each with a master
prompt and a ten-phase institutional workflow. This application selects 3 components and 9
controls (90 tasks). The selection is stated, not total coverage.

### Selected components

| # | Package | Controls | Why it applies |
|---|---|---|---|
| 1 | **SSC-113** Tool-Observation Interface | 021, 022, 058 | Ghidra output is the observation this agent acts on; its input and output contracts and integrity behaviour are the seam. |
| 2 | **SSC-124** Cross-Module Messaging Protocol | 017, 027, 030 | Every job is a message between host, worker and Atari client; state transitions and authorization are the protocol. |
| 3 | **SSC-141** Uncertainty Self-Assessment | 015, 052, 007 | A decompilation is uncertain; the agent must state what it did not establish and treat binary-derived text as untrusted. |

## Constraints

- INSTITUTIONAL_PROMPT_STANDARD v3.0.1 rules apply: source text authoritative, no invented
  evidence, close only against an exact version with hashes, independent review independent,
  consequential actions authorized and reversible.
- Dispositions: PASS / FAIL / WAIVED / NOT-APPLICABLE only. This application uses PASS, FAIL
  and BLOCKED; BLOCKED is recorded where the standard's human act has not occurred, and is
  not upgraded to PASS.
- The wash folder is read-only; work happens in this repository and its scratch.
- Engineering conformance does not establish sentience; the subject makes no such claim.

## Steps

1. Read `wash/BINDING_NOTE.md`; confirm the subject's inputs, outputs, owned state, side
   effects and existing gates.
2. Run `python verify.py` and record the result as the baseline.
3. For each control in the workflow series, read the authoritative block in the named
   component file at the task anchor.
4. Execute the ten tasks in order, mapping each deliverable onto this repository's artifacts,
   tests, receipts or runbooks.
5. Record one ledger row per task: artifact, command, result, gate met, disposition, hash.
6. Re-run `python verify.py` and the tests; a regression reopens the affected tasks.
7. Emit the verdict; list every BLOCKED human act and every FAIL gap.

## Success criteria

- Every task ID in the workflow series has a ledger row backed by a path or a named act.
- No control is closed while one of its tasks is FAIL.
- The subject suite still passes after the record is added.
- Verified and declared claims stay separated.

## Outputs

`wash/SERIES_LEDGER.csv`, `wash/PACKAGE_*_BASELINE.txt`, `wash/BINDING_NOTE.md`,
`wash/WASH_VERDICT.md`, `wash/WASH.json`, this prompt and the workflow series.
