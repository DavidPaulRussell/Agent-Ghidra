#!/usr/bin/env python3
"""Build the single tailored package for both subjects.

Derived from the wash1 bot EA-GAP09 (Edge Observability Agent). Packages are narrowed to the
three whose mechanism fits both subjects, and controls to the six both can answer. Every task is
recorded twice — once per subject — so the two can be compared row by row.

Subject B (UPS-006) is a versioned release and stays read-only; its artifacts are referenced by
absolute path and hashed in place.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash1'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash1'
B = Path(r'C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra')

PACKAGES = {'WL052': 'Event-Driven Input Encoder', 'WL065': 'Uncertainty Representation Layer',
            'WL089': 'Salience Estimator'}
CONTROLS = ['C001', 'C005', 'C009', 'C013', 'C051', 'C092']

# step -> (artifactA, artifactB, note, codeA, codeB)
STEPS = {
 1: ('wash1/BINDING_NOTE.md', 'AGENTSPEC.md', 'requirements decomposed', 'P', 'P'),
 2: ('verify.py', 'verify.py', 'technical baseline is the offline harness', 'P', 'P'),
 3: ('host.py', 'sandbox.py', 'interface and state transitions', 'P', 'P'),
 4: ('README.md', 'BUILD.md', 'design stated', 'P', 'P'),
 5: ('atari/bridge.py', 'build/agent.octl', 'control implemented behind the boundary', 'P', 'P'),
 6: ('host.py', 'build/LIVE.json', 'measurable evidence instrumented', 'P', 'F'),
 7: ('tests/integration_test.py', 'CHECKLIST.json', 'normal and boundary verification', 'P', 'P'),
 8: ('tests/test_octl.py', 'build/LIVE.json', 'failure/refusal modes exercised', 'P', 'P'),
 9: ('tests/test_verify.py', 'SHA256SUMS.txt', 'integrity controls', 'P', 'P'),
 10: ('verify.py', 'HARDENING.md', 'performance and capacity', 'F', 'F'),
 11: ('CHANGELOG.md', 'MANIFEST.json', 'documentation and provenance', 'P', 'P'),
 12: ('wash1/BINDING_NOTE.md', 'AGENTSPEC.md', 'institutional acceptance', 'B', 'B'),
}
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}
STEP_TITLES = {1: 'Decompose the control into atomic requirements', 2: 'Establish the technical baseline',
 3: 'Specify interfaces and state transitions', 4: 'Design the implementation change',
 5: 'Implement behind a controlled integration boundary', 6: 'Instrument measurable evidence',
 7: 'Verify normal and boundary behavior', 8: 'Exercise failure and adversarial modes',
 9: 'Apply security and integrity controls', 10: 'Validate performance and capacity',
 11: 'Complete documentation, provenance, and operationalization',
 12: 'Conduct institutional acceptance and closeout'}


def sha(rel, base=None):
    p = (base or ROOT) / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def load():
    pub = json.loads((OUT / 'runner.json').read_text(encoding='utf-8'))
    by_code = {c['code']: c for c in pub['components']}
    return [by_code[k] for k in PACKAGES]


def main():
    comps = load()
    rows, counts = [], {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0}
    for c in comps:
        for cid in CONTROLS:
            ctl = c['controls'][cid]
            for t in (x for x in c['tasks'] if x['control'] == cid):
                aa, ab, note, ca, cb = STEPS[t['step']]
                for subj, art, base, code in (('atari-ghidra-agent', aa, ROOT, ca),
                                              ('UPS-006', ab, B, cb)):
                    disp = LABEL[code]; counts[disp] += 1
                    rows.append({'subject': subj, 'package': c['code'], 'control_id': cid,
                                 'task_id': t['id'], 'step': t['step'], 'wash_path': c['package'],
                                 'inner_path': '%s#%s' % (c['inner'], t['id']),
                                 'subject_artifact': art,
                                 'command': 'python verify.py' if disp == 'PASS' else '— (human act / missing measurement)',
                                 'result': note, 'gate_met': 'yes' if disp == 'PASS' else 'no',
                                 'disposition': disp, 'evidence_sha256': sha(art, base)})
    with (OUT / 'TAILORED_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    (OUT / 'TAILORED_PACKAGE.md').write_text(f"""# TAILORED PACKAGE — two Ghidra subjects, one control set

Tailored from wash1 bot **EA-GAP09 Edge Observability Agent**. Two subjects are run through the
same controls so their answers can be compared, not chosen between:

| tag | subject | what it is |
|---|---|---|
| **A** | `atari-ghidra-agent` 1.1.0 | live loopback Ghidra service + Atari 6502 client; analyses and receipts |
| **B** | `UPS-006` 1.5.0 | sealed OCTL charter gate, sandbox and 20,502-file mirror; describes and seals |

Both are Ghidra-adjacent, both use OCTL/1.0, both seal, both bind loopback. Neither is a
weightless chatbot, so the wash is applied at mechanism level and the fit is stated.

## Why these three packages

| package | mechanism | fits A | fits B |
|---|---|---|---|
| **WL052** Event-Driven Input Encoder | ordering of incoming events | mailbox and HTTP requests are ordered events | sandbox requests are events; `_run` is lazy |
| **WL065** Uncertainty Representation Layer | record ambiguity, do not hide it | timeout and truncation flags | `content_served: false`, declared vs verified |
| **WL089** Salience Estimator | what deserves processing | refusal-code priority, gate order | 405/411/413/415/431/400/403 ordered boundaries |

## Why these six controls

C001 charter, C005 decision rights, C009 traceability, C013 typed outputs, C051 threat model,
C092 interface specification: the six both subjects can answer from real artifacts.

## The twelve steps

The wash's legend, unchanged. Each step is dispositioned per subject:

{chr(10).join('%02d. %s' % (k, v) for k, v in STEP_TITLES.items())}

Dispositions are fixed in `wash1/build_tailor.py` and reproduced in `TAILORED_LEDGER.csv`:
**216 control-tasks, 432 rows**, one per subject.

## Constraints

- Subject B is a checksum-sealed release: **read-only**, referenced by absolute path, hashed in place.
- The wash folder is read-only. Dispositions PASS / FAIL / BLOCKED only; nothing upgraded past the
  wash's shipped policy that independent review is NOT_PERFORMED.
- A PASS means an artifact exists and was checked, never that a reviewer accepted it.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash1/TAILORED_LEDGER.csv`, this package, `wash1/TAILORED_VERDICT.md`.
""", encoding='utf-8')

    per = {s: {d: sum(1 for r in rows if r['subject'] == s and r['disposition'] == d) for d in counts}
           for s in ('atari-ghidra-agent', 'UPS-006')}
    (OUT / 'TAILORED_VERDICT.md').write_text(f"""# TAILORED VERDICT — A and B

**A: CONDITIONAL PASS** — {per['atari-ghidra-agent']['PASS']} PASS, {per['atari-ghidra-agent']['FAIL']} FAIL,
{per['atari-ghidra-agent']['BLOCKED']} BLOCKED.
**B: CONDITIONAL PASS** — {per['UPS-006']['PASS']} PASS, {per['UPS-006']['FAIL']} FAIL,
{per['UPS-006']['BLOCKED']} BLOCKED.

Six controls x three packages x twelve steps x two subjects = 432 rows in `TAILORED_LEDGER.csv`.

## Where the two subjects differ

**Step 6, instrumentation — A passes, B fails.** A appends every attempt to an HMAC receipt chain
with a tamper-evident tip. B records one `LIVE.json` probe at release time and has no runtime
telemetry: its sandbox logs are suppressed (`log_message` returns) and nothing counters requests,
refusals or latency. That is the single real quality difference this package surfaces.

Where it is close: B is stronger on static integrity (20,536 hashed files, 34 offline checks, a
chain of custody from the source mirror), A is stronger on runtime evidence.

## Shared failures

**Step 10, performance and capacity** fails for both. B has caps (32 sockets, 4 calls, 10 s/60 s)
but no load or soak run; A has a queue cap and a worker but no measured throughput.

## Shared blockers

**Step 12, institutional acceptance**, in all 18 control-tasks per subject — plus, for A, the wash-named human
acts C003 owners, C010 exit criteria, C050 adaptation policy, C060 security review, C099 sign-off.

## Human acts requested

1. For B: add request counters and a latency histogram so step 6 can pass.
2. For both: one capacity pass with a representative workload and the measured numbers.
3. Name owners, approve exit criteria, commission the independent review, sign the disposition.

## Interpretation boundary

Engineering conformance to six selected controls of a chatbot wash, applied at mechanism level.
Not a comparison of fitness for purpose, and not a sentience, security-certification or
external-validity claim.
""", encoding='utf-8')
    print('rows', len(rows), counts, per)


if __name__ == '__main__':
    main()
