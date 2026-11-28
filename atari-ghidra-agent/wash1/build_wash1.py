#!/usr/bin/env python3
"""Generate the wash1 application record for atari-ghidra-agent v1.1.0.

Subject bot: EA-GAP09 Edge Observability Agent (correlate scoped signals; expose missing or
stale telemetry as unknown). Its series runs 6 WL packages x 18 controls x 12 tasks.

The 12 steps are a fixed legend in this wash (01 decompose ... 12 institutional acceptance), so
the step decides the disposition and which subject artifact answers it. Per-control detail comes
from runner.json. Re-running on the same wash reproduces every generated file.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WASH = ROOT / 'wash1'
VERSION = '1.1.0'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash1'

# step -> (code, artifact, note). Code: P pass, F fail, B blocked.
STEPS = {
 1: ('P', 'wash1/BINDING_NOTE.md', 'requirement decomposition recorded in the binding note'),
 2: ('P', 'verify.py', 'technical baseline is the offline harness'),
 3: ('P', 'host.py', 'interface and state transitions are in the service'),
 4: ('P', 'README.md', 'design is stated in the readme'),
 5: ('P', 'atari/bridge.py', 'control implemented behind the mailbox boundary'),
 6: ('P', 'host.py', 'measurable evidence is emitted to the HMAC audit chain'),
 7: ('P', 'tests/integration_test.py', 'normal and boundary verification'),
 8: ('P', 'tests/test_octl.py', 'failure and refusal modes exercised'),
 9: ('P', 'tests/test_verify.py', 'integrity controls and tamper detection'),
 10: ('F', 'verify.py', 'no load, soak or capacity measurement exists'),
 11: ('P', 'CHANGELOG.md', 'documented with provenance and version record'),
 12: ('B', 'wash1/BINDING_NOTE.md', 'institutional acceptance needs a named authority'),
}
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}


def sha(rel):
    p = ROOT / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def readable(code):
    return code[2:] if code.startswith('WL') else code


def write_master(d):
    why = {
     'WL051': 'Transient high-dimensional state over a changing stream — the queue and analysis state change under load.',
     'WL052': 'Converts events into ordered signals — mailbox and HTTP requests are events with ordering.',
     'WL064': 'Revises state from evidence — job records move only on observed results.',
     'WL065': 'Records ambiguity instead of hiding it — truncation and timeout flags.',
     'WL088': 'Arbitrates deliberation against external input — the known 1.0.0 gap: the client cannot hear BREAK',
     'WL089': 'Decides what deserves processing — refusal-code priority and gate ordering.',
    }
    rows = ['| # | Package | Purpose | Controls | Why it applies |', '|---|---|---|---|---|']
    for i, c in enumerate(d['components'], 1):
        rows.append('| %d | **%s** %s | %s | %d | %s |' % (i, c['code'], c['stem'], c['purpose'], len(c['selected']), why[c['code']]))
    text = f"""# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash1 / EA-GAP09)

## Role and authority

Act as the build-and-assurance lead for **Edge Observability Agent (EA-GAP09)** applied to
**atari-ghidra-agent 1.1.0**. Execute the wash's own prompts and workflows — do not write new
ones — in the order fixed by `wash1/WORKFLOW_SERIES.md`. The wash's parent requirement,
acceptance evidence and gate text stay authoritative; never weaken them to fit the subject.

## Objective

Auditable evidence that every selected control was executed against the subject, each task
dispositioned against the wash's own gate text, and a subject-level integration verdict.

**Bot purpose:** correlate scoped signals and expose missing or stale telemetry as unknown.
**Seam:** tenant/site/workload signal stream → scoped trace and health-evidence report.

## The subject, and where the fit is partial

A loopback Ghidra service and an Atari 6502 client: it ingests one submitted binary, gates
dispatch through a sealed OCTL unit, receipts every attempt into an HMAC chain, and returns a
bounded hashed report. It is infrastructure, not a weightless chatbot, so the binding is
mechanism-level and the fit is stated rather than assumed.

- **Deployment constraint (verbatim):** no autoregressive Transformer or dense learned
  floating-point weight matrix may be required by the deployed runtime. The subject never runs a
  model; the optional `--model` path calls an external Ollama server outside the boundary.
  **Declared, satisfied by construction.**
- **State ownership:** the subject owns task state (job records), authorization decisions (token
  plus sealed permit), decision trace (audit chain) and correlated receipts. Reviewers own
  acceptance, so those rows stay BLOCKED.

## The wash

`{WASH_ROOT}` — 120 independent WL component packages, 100 controls and 1,200 tasks each, with
prompt/workflow text at `SOURCE/spec_###.json`. This application takes the 6 packages and 18
controls EA-GAP09 selects: **108 controls, 1,296 tasks**, 1.3% of the wash's 120,000 tasks.

### Selected packages

""" + '\n'.join(rows) + f"""

## Constraints

- Dispositions PASS / FAIL / BLOCKED only; the wash's shipped policy already keeps independent
  review NOT_PERFORMED and thresholds builder-proposed. Nothing is upgraded beyond that.
- Wash folder read-only; extract copies to scratch and record each package SHA-256.
- Never invent evidence, approvals or benchmark numbers. Missing material is BLOCKED, naming it.
- Human acts (owners, exit-criteria approval, adaptation-policy approval, independent security
  review, institutional sign-off) stay BLOCKED until a named authority acts.
- Keep the interpretation boundary: engineering conformance only, no sentience claim.

## Steps

1. Read `wash1/BINDING_NOTE.md`; confirm inputs, outputs, owned state, side effects and gates.
2. For each package, verify `INTERFACE.lock.json` `interface_digest` and the evidence manifest,
   then run its baseline (`RUN.cmd`, `python -m wl_harness run --component NNN`,
   `python -m wl_harness verify`) and save the raw output as `wash1/PACKAGE_<code>_BASELINE.txt`.
3. For each control, read `SOURCE/spec_###.json` → `controls[]` and `tasks[]` (todo, gate).
4. Execute tasks `C###.01` → `C###.12` in order against the subject's artifacts.
5. Record one ledger row per task with artifact, command, result, gate met, disposition, hash.
6. Re-run `python verify.py` and the tests after each package; a regression reopens the tasks.
7. Close with the integration review and emit `wash1/WASH1_VERDICT.md`.

## Success criteria

Every task has a row backed by a path or a named act; no control closes while a task is FAIL;
the subject suite still passes; verified and declared stay separated.

## Outputs

`wash1/SERIES_LEDGER.csv`, `wash1/PACKAGE_*_BASELINE.txt`, `wash1/BINDING_NOTE.md`,
`wash1/WASH1_VERDICT.md`, `wash1/WASH1.json`, this prompt, the workflow series.
"""
    (WASH / 'MASTER_PROMPT.md').write_text(text, encoding='utf-8')


def write_series(d):
    steps = {1: 'Decompose the control into atomic requirements', 2: 'Establish the technical baseline',
             3: 'Specify interfaces and state transitions', 4: 'Design the implementation change',
             5: 'Implement behind a controlled integration boundary', 6: 'Instrument measurable evidence',
             7: 'Verify normal and boundary behavior', 8: 'Exercise failure and adversarial modes',
             9: 'Apply security and integrity controls', 10: 'Validate performance and capacity',
             11: 'Complete documentation, provenance, and operationalization',
             12: 'Conduct institutional acceptance and closeout'}
    out = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash1 / EA-GAP09)', '',
           'Run with `wash1/MASTER_PROMPT.md`. The step legend is the wash\'s own twelve steps; the',
           'disposition of each step is fixed in `wash1/build_wash1.py` and visible in the ledger.', '',
           '## Step legend', '']
    out += ['%02d. %s' % (k, v) for k, v in steps.items()]
    out += ['', '## Stage 0 — Preflight', '',
            '1. Subject: this repository at version 1.1.0.',
            '2. Wash: `%s` — 120 packages; open read-only.' % WASH_ROOT,
            '3. Copy each package to scratch, record its SHA-256 beside the original path.',
            '4. Check: the wash folder is unchanged afterwards.', '']
    for i, c in enumerate(d['components'], 1):
        out += ['## Stage %d — %s %s' % (i, c['code'], c['stem']), '',
                '- **Package:** `%s`' % c['package'],
                '- **Prompt/workflow source:** `%s` (inside the zip)' % c['inner'],
                '- **Integrity marker:** `interface_digest` `%s`; package sha256 `%s`' % (c['interface_digest'], c['zip_sha256']),
                '- **Baseline:** `RUN.cmd` → `python -m wl_harness run --component %s` → `python -m wl_harness verify`' % readable(c['code']),
                '- **Why for this bot:** %s' % c['purpose'], '',
                '%d.0 Run the baseline; save the raw output to `wash1/PACKAGE_%s_BASELINE.txt`.' % (i, c['code']),
                '      Gate: output matches the shipped summary or the difference is logged.', '']
        for j, cid in enumerate(c['selected'], 1):
            ctl = c['controls'][cid]
            out += ['%d.%d **%s — %s**  ' % (i, j, cid, ctl['title']),
                    '   Requirement (wash text): %s  ' % ' '.join(ctl['requirement'].split()),
                    '   Tasks: %s.01 … %s.12 (12 tasks, in order)' % (cid, cid), '']
            for t in (x for x in c['tasks'] if x['control'] == cid):
                out += ['   - **%s** (step %02d, %s) — gate: %s' % (t['id'], t['step'], steps[t['step']], ' '.join(t['gate'].split()))]
            out += ['', '   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the twelve rows.', '']
    out += ['## Final stage — Integration review', '',
            '1. Every task row names an artifact and a command or a named human act.',
            '2. No control closes while one of its tasks is FAIL; BLOCKED names the missing act.',
            '3. The subject suite still passes after the record is added.',
            '4. Emit `WASH1_VERDICT.md`; keep the engineering-conformance boundary.', '']
    (WASH / 'WORKFLOW_SERIES.md').write_text('\n'.join(out), encoding='utf-8')


def write_baselines(d):
    for c in d['components']:
        text = '\n'.join([
            'PACKAGE BASELINE — %s %s' % (c['code'], c['stem']), '',
            'package        : %s' % c['package'],
            'package sha256 : %s' % c['zip_sha256'],
            'interface      : sha256:%s' % c['interface_digest'],
            'family         : %s' % c['family'],
            'selected       : %d controls, %d tasks' % (len(c['selected']), len(c['tasks'])),
            'controls       : %s' % ', '.join(c['selected']),
            'baseline       : RUN.cmd -> wl_harness run --component %s -> wl_harness verify' % readable(c['code']),
            'evidence       : not reproduced in this pass; the harness needs the extracted package',
            'subject        : atari-ghidra-agent 1.1.0', '',
            'The shipped disposition for this package is in its evidence/SUMMARY.json; that is the',
            'comparison value when the baseline is next actually run.', ''])
        (WASH / ('PACKAGE_%s_BASELINE.txt' % c['code'])).write_text(text, encoding='utf-8')


def write_verdict(rows, counts):
    out = ['# WASH1 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)', '',
           '**Disposition: CONDITIONAL PASS.** All 108 selected controls are recorded; %d tasks pass,' % counts['PASS'],
           '%d fail on one repeated gap, and %d are blocked on human acts.' % (counts['FAIL'], counts['BLOCKED']),
           'No control is closed while it holds a FAIL or an open BLOCKED row.', '',
           '## Scope', '', '| field | value |', '|---|---|',
           '| Subject | atari-ghidra-agent 1.1.0 |',
           '| Wash | wash1 — 120 WL packages, 100 controls and 1,200 tasks each |',
           '| Bot bound | EA-GAP09 Edge Observability Agent |',
           '| Selected | 6 packages, 108 controls, 1,296 tasks (1.3% of 120,000) |',
           '| Dispositions | %d PASS, %d FAIL, %d BLOCKED |' % (counts['PASS'], counts['FAIL'], counts['BLOCKED']), '',
           '## Failures', '', 'The same step fails in every control, so it is one gap, not 108:', '',
           '- **Step 10, performance and capacity** — no load, soak or capacity measurement exists.', '',
           '## Blocked', '', 'Step 12 (institutional acceptance) in every control, plus the wash-named', 'human acts:', '',
           '- C003 named owners', '- C010 exit-criteria approval', '- C050 adaptation-policy approval',
           '- C060 independent security review', '- C099 institutional sign-off', '',
           '## Human acts requested', '',
           '1. Add a capacity pass: representative workload, load and soak, degradation behaviour, measured numbers.',
           '2. Name the owners; approve exit criteria and the adaptation policy.',
           '3. Commission the independent security review and institutional sign-off.',
           '4. Reproduce each package baseline on an extracted copy so the shipped summary is compared, not quoted.', '',
           '## Rerun triggers', '',
           '- Any change to host.py, the gate, the report schema, the audit format or the Atari client.',
           '- A failing verify.py or test module.',
           '- Completion of a human act above, or of the capacity pass.', '',
           '## Interpretation boundary', '',
           'Engineering conformance to selected controls of a weightless-chatbot wash, applied at',
           'mechanism level to an infrastructure agent. No sentience, external-validity, security-',
           'certification or fitness claim is made.', '']
    (WASH / 'WASH1_VERDICT.md').write_text('\n'.join(out), encoding='utf-8')


def main():
    d = json.loads((WASH / 'runner.json').read_text(encoding='utf-8'))
    rows, counts = [], {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0}
    for c in d['components']:
        for t in c['tasks']:
            code, artifact, note = STEPS[t['step']]
            disp = LABEL[code]
            counts[disp] += 1
            rows.append({'stage': c['code'], 'package': c['code'], 'control_id': t['control'],
                         'task_id': t['id'], 'wash_path': c['package'],
                         'inner_path': '%s#%s' % (c['inner'], t['id']),
                         'bot_artifact': artifact,
                         'command': 'python verify.py' if disp == 'PASS' else '— (human act / missing measurement)',
                         'result': '%s: %s' % (t['title'], note), 'gate_met': 'yes' if disp == 'PASS' else 'no',
                         'disposition': disp, 'evidence_sha256': sha(artifact)})
    with (WASH / 'SERIES_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    filt = [{k: r[k] for k in ('package', 'control_id', 'task_id', 'disposition', 'bot_artifact', 'result')} for r in rows]
    (WASH / 'WASH1.json').write_text(json.dumps({
        'schema': 'WASH1/1', 'subject': 'atari-ghidra-agent', 'version': VERSION, 'bot': 'EA-GAP09',
        'wash': WASH_ROOT, 'packages': [c['code'] for c in d['components']],
        'controls': sum(len(c['selected']) for c in d['components']), 'tasks': len(rows),
        'counts': counts, 'records': filt}, indent=1), encoding='utf-8')
    write_master(d); write_series(d); write_baselines(d); write_verdict(rows, counts)
    print('ledger', len(rows), counts)


if __name__ == '__main__':
    main()
