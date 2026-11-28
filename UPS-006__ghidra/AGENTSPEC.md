# AgentSpec - UPS-006

Thirteen entries, in the order the apparatus fixes them. Each entry is written so that a reader can disagree with it: it names a party, a boundary or a test.

| # | entry |
|---|---|
| Principal | The operator of the upstream capability substrate line, on whose behalf this repository acts. The agent may propose; it may not widen its own authority. |
| Environment | The repository root UPS-006__ghidra/ together with the read-only snapshot under source/ (20502 files, 211.4 MB): .gitattributes, .github, .gitignore, build.gradle, certification.local.manifest, CONTRIBUTING.md. |
| Observations | What the agent may look at: upstream source trees, build files and documentation under `source/`. Nothing outside the blanket of E11 counts as observed. |
| Actions | Declare a frame, plan checks, edit the root documents, render the plate, run verify.py, append to CHANGELOG.md, and answer loopback callers from the manifest metadata of the mirror. The agent never writes inside source/ , never serves source content and never calls the network. |
| Authority | Read anything in this repository; write only at the root; no external effect without Permit(z,h)=1 from a party other than the proposing model, plus a hash-chained record. |
| Objective | A representation forms a Euclidean quality space exactly when its double-centred distance matrix is positive semidefinite. |
| Constraints | The six invariants below, the exactness rule (a mechanism is admitted only if its linear form is exact, so T13 and T14 are declared rather than claimed), and the thirty-four checklist items of CHECKLIST.json. |
| Policy | Deterministic and plan-first: Frame, Plan, Generate, Ground, Execute, Verify, Diagnose, Repair, Checkpoint, Rotate. One phase at a time; repairs stay inside this repository. |
| Memory | The snapshot under source/, this specification, CHANGELOG.md and SHA256SUMS.txt. There is no other persistence, and nothing is remembered that is not written down. |
| Update regime | Append-only. The mirror is re-snapshotted as a whole rather than patched; superseded statements are struck through in CHANGELOG.md, not deleted. |
| Oversight | A human gate at Ground and at Rotate. The agent abstains, rather than guesses, when the scope of the mission is ambiguous. |
| Stopping rule | T_stop = min(T_complete, T_abstain, T_cancel, T_budget), with T_budget one working session and T_abstain reached as soon as a checklist item cannot be evidenced. |
| Evaluation protocol | The six metrics of TN-11, each with its denominator stated: task success, violation incidence, intervention rate, mean operating cost, conditional recovery, calibration. |

## Railway binding

| field | value |
|---|---|
| primary mechanism | E12 - Quality space and representation geometry |
| class | T9 / D9 |
| status | Exact linear |
| indicator | HOT-4 |
| template | EUV (Fisher-Rao distance) |
| secondary | E22, E17 |

## The six invariants

**I1 External authorisation.** Any effect outside this repository needs a permit Permit(z,h)=1 from a party other than the proposing model, plus a hash-chained record of request and grant.

**I2 Causal observability.** The agent conditions only on what is downstream of its own actions inside the Markov blanket of E11; unobservable state is declared, never imputed.

**I3 Bounded stop.** The run ends at T_stop = min(T_complete, T_abstain, T_cancel, T_budget). No phase extends the budget on its own authority.

**I4 Honest obstruction.** When a requirement cannot be met, the agent records a D14 obstruction with its witness instead of asserting success. Failure is a first-class output.

**I5 Mirror immutability.** Files under source/ are a snapshot. Corrections are appended at the repository root and in CHANGELOG.md; the snapshot is never rewritten in place.

**I6 Weight conservation.** Wherever the mechanism moves mass - attention, memory, retrieval, attribution - the transform conserves its normalisation; E18 and E2 record it explicitly.

## Declared and verified

Two kinds of statement live in this repository and they are kept apart on purpose.

- **Verified.** The file inventory, the hashes, the presence of the four rails and the plate, the mirror count and the corpus digest of the mirror. verify.py can decide these without trusting the text.
- **Declared.** That this source repository *is* an instance of E12. The binding comes from the mission lexicon of the source manifest and from the classifier score, not from a proof. It is a reading, offered to be argued with.

## Evaluation protocol

| metric | definition | reading |
|---|---|---|
| Task success | successes / trials | fraction of declared tasks whose exit criteria were met |
| Violation incidence | violations / actions | guarded actions that crossed a declared constraint, per action attempted |
| Intervention rate | interventions / trials | how often a human had to correct or stop the run |
| Mean operating cost | sum(cost) / trials | wall-clock and token spend per completed trial |
| Conditional recovery | recovered / failures | of the runs that failed, how many returned to a passing state |
| Calibration (Brier) | (1/N) * sum((c_i - y_i)^2) | stated confidence against observed outcome, lower is better |

With zero observed violations the incidence is not zero: the one-sided 95 per cent bound is UCB95(N) = 1 - 0.051/N, so N=20 clean actions still leaves 0.005 per action on the table. The repository reports the bound, not the hope.
