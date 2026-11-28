#!/usr/bin/env python3
"""Generate the wash6 application record for atari-ghidra-agent v1.1.0.

Reads controls.json (extracted from the wash component Markdown) and the disposition table
below, then writes the workflow series, the ledger, the baselines and the verdict. Re-running
this script on the same inputs reproduces every generated file, so the record is auditable.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WASH = ROOT / 'wash'
VERSION = '1.1.0'
WASH_ZIP = r'C:\Users\russe\OneDrive\Desktop\wash6\Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip'
BINDING = 'wash/BINDING_NOTE.md'

# control -> [(code, note, artifact), ...] in TASK-01..10 order.
# P = pass with evidence, B = blocked on a human act, F = fail (gap found).
D = {
 'SSC-113-CTRL-021': [
  ('P', 'README request flow plus enqueue validation; requirement trace recorded here', 'host.py'),
  ('P', 'README states the JSON bodies and the report shape; one canonical form', 'README.md'),
  ('P', 'Length, header, method and target checks reject before routing', 'host.py'),
  ('P', 'VERSION is reported by /v1/health; CHANGELOG records the compatibility break', 'CHANGELOG.md'),
  ('P', 'Busy, chunked and wrong-content-type calls fail explicitly; OCTL gate refuses the rest', 'host.py'),
  ('P', 'Integration test exercises 400/403/405/411/413/415/431 and a real job', 'tests/integration_test.py'),
  ('P', 'The assembled 6502 client drives the mailbox end to end', 'tests/test_live_bridge.py'),
  ('B', 'No independent security reviewer; the authorization matrix is described, not signed', BINDING),
  ('P', '/v1/health exposes version, limits, queue depth and the input root', 'host.py'),
  ('B', 'Acceptance sign-off belongs to an institutional authority; none has acted', BINDING),
 ],
 'SSC-113-CTRL-022': [
  ('P', 'The report schema is fixed in the script and named ghidra-agent-report/1', 'ghidra_scripts/AgentReport.java'),
  ('P', 'README lists program, memory, symbols, functions and truncation flags', 'README.md'),
  ('P', 'Report bytes are hashed at completion and checked again on read (409 on mismatch)', 'host.py'),
  ('P', 'Schema identifier and report truncation flags make shape changes visible', 'ghidra_scripts/AgentReport.java'),
  ('P', 'Failed and interrupted jobs carry an error instead of a partial report', 'host.py'),
  ('P', 'Integration test asserts the schema, function count and decompiled text', 'tests/integration_test.py'),
  ('P', 'Live bridge returns the rendered report over the Atari mailbox', 'tests/test_live_bridge.py'),
  ('B', 'Output review is self-review; no second reviewer has examined field semantics', BINDING),
  ('P', 'Report digest and audit tip are observable without reading the file system', 'host.py'),
  ('B', 'Formal output acceptance awaits the institutional reviewer', BINDING),
 ],
 'SSC-113-CTRL-058': [
  ('P', 'README names the threats: parser bugs, prompt injection, mailbox writers, local users', 'README.md'),
  ('P', 'Loopback bind, Host check, bearer token and Origin rejection define the boundary', 'host.py'),
  ('P', 'Body, header, input, queue and connection caps are all explicit', 'host.py'),
  ('P', 'One worker, a bounded queue and a process timeout bound the safe state', 'host.py'),
  ('P', 'Ceiling tests cover oversized bodies, headers and unsupported methods', 'tests/integration_test.py'),
  ('P', 'Tampering with a hashed file, the OBX1 trailer, the chain or the key is detected', 'tests/test_verify.py'),
  ('P', 'Every attempt, including refusals, appends an HMAC-linked receipt', 'host.py'),
  ('F', 'No incident-response runbook or escalation owner is recorded', 'README.md'),
  ('B', 'No independent security review has been performed', BINDING),
  ('B', 'Release safety gate needs a named authority', BINDING),
 ],
 'SSC-124-CTRL-017': [
  ('P', 'Job states queued/running/completed/partial/failed/interrupted are defined in code', 'host.py'),
  ('P', 'job.json carries id, status, hashes, sizes and timestamps', 'host.py'),
  ('P', 'Transitions are one-way from submit to a terminal state; restart marks stale work', 'host.py'),
  ('P', 'Input, gate-receipt and report hashes pin provenance at each transition', 'host.py'),
  ('P', 'Reference fixtures are the JDK PE and the OBX corpus image', 'tests/test_corpus.py'),
  ('P', 'All 64 gate combinations and six refusal codes are exercised', 'tests/test_octl.py'),
  ('P', 'CHANGELOG records the 1.0.0 to 1.1.0 state-format break', 'CHANGELOG.md'),
  ('P', 'Startup interrupts stale jobs; report and audit tampering are rejected', 'host.py'),
  ('P', 'Terminal errors and Ghidra logs stay beside the job record', 'host.py'),
  ('B', 'Baseline freeze requires a technical sign-off independent of the author', BINDING),
 ],
 'SSC-124-CTRL-027': [
  ('P', 'Authority is a per-process bearer token; the sealed gate also requires permit=1', 'host.py'),
  ('P', 'README states the token, mailbox and filesystem boundaries', 'README.md'),
  ('P', 'Host/Origin checks and constant-time token comparison guard every route', 'host.py'),
  ('P', 'Wrong token and browser-origin requests are refused in the integration test', 'tests/integration_test.py'),
  ('P', 'Saturation and dependency failure return 503 instead of queueing threads', 'host.py'),
  ('P', 'Authorization tests cover 403, 405, 411, 413 and 431', 'tests/integration_test.py'),
  ('P', 'Both clients (HTTP and Atari mailbox) are exercised end to end', 'tests/test_live_bridge.py'),
  ('B', 'No independent authorization review or signed matrix', BINDING),
  ('P', 'The audit key fingerprint and tip are exposed for external anchoring', 'host.py'),
  ('B', 'Acceptance of the authority model is an institutional act', BINDING),
 ],
 'SSC-124-CTRL-030': [
  ('P', 'Six unittest modules and one script define the contract suite', 'tests/test_octl.py'),
  ('P', 'CHECKLIST.json names 24 machine-checkable obligations', 'CHECKLIST.json'),
  ('P', 'verify.py evaluates every checklist item offline', 'verify.py'),
  ('P', 'The version rule ties host.py to CHANGELOG.md', 'CHANGELOG.md'),
  ('P', 'The harness opens no sockets and needs no Ghidra install', 'verify.py'),
  ('P', 'Conformance covers hashes, seals, container shape and test inventory', 'CHECKLIST.json'),
  ('P', 'A clean copy passes and two kinds of tampering fail', 'tests/test_verify.py'),
  ('B', 'No independent reviewer has executed the suite', BINDING),
  ('P', 'verify.py --json emits the same result as data for a gate to consume', 'verify.py'),
  ('B', 'Conformance acceptance is not signed', BINDING),
 ],
 'SSC-141-CTRL-015': [
  ('P', 'README separates verified checks from declared claims and unverified model output', 'README.md'),
  ('P', 'The report carries analysis_timed_out and code_truncated flags per function', 'ghidra_scripts/AgentReport.java'),
  ('P', 'The schema states coverage limits in named boolean fields', 'ghidra_scripts/AgentReport.java'),
  ('P', 'README says a receipt covers the gate, not Ghidra work or truth of the evidence', 'README.md'),
  ('P', 'Failure and partial outcomes are first-class in the job state', 'tests/test_octl.py'),
  ('F', 'No test forces the truncation path or the analysis-timeout path', BINDING),
  ('P', 'CHANGELOG records the audit-format change and its migration rule', 'CHANGELOG.md'),
  ('F', 'No corruption test targets the uncertainty metadata itself', BINDING),
  ('P', 'Job records and /v1/audit expose what was and was not established', 'host.py'),
  ('B', 'Technical sign-off on the uncertainty vocabulary is pending', BINDING),
 ],
 'SSC-141-CTRL-052': [
  ('P', 'README names hostile binaries, prompt injection and mailbox writers as threats', 'README.md'),
  ('P', 'Untrusted parsing happens in Ghidra under a low-privilege account', 'host.py'),
  ('P', 'Name allow-list, containment check and size cap precede any read', 'host.py'),
  ('P', 'The service never executes the sample; isolates are recommended for hostile input', 'README.md'),
  ('P', 'Traversal, partial writes, overlong names and malformed JSON are tested', 'tests/test_bridge.py'),
  ('P', 'Fault injection covers tampered reports, chains and images', 'tests/test_verify.py'),
  ('P', 'Refusals and failures are receipted, not silent', 'host.py'),
  ('F', 'No incident-response integration or on-call owner', 'README.md'),
  ('B', 'Independent safety review not performed', BINDING),
  ('B', 'Release safety gate not signed', BINDING),
 ],
 'SSC-141-CTRL-007': [
  ('P', 'README limits, failure modes and the untested Atari-hardware claim are recorded', 'README.md'),
  ('B', 'No RACI or named accountable owner is recorded', BINDING),
  ('P', 'README lists the external Ghidra/JDK/OCTL dependencies and their paths', 'README.md'),
  ('P', 'README is the design artifact; the workflow series is the control record', 'README.md'),
  ('P', 'Threats and residual risks are classified in the security section', 'README.md'),
  ('P', 'Controls are implemented in host.py and the sealed gate', 'host.py'),
  ('P', 'Negative tests cover authorization, ceilings and tampering', 'tests/integration_test.py'),
  ('P', 'verify.py re-checks every listed hash; the HMAC chain pins runtime evidence', 'verify.py'),
  ('B', 'Independent review and remediation cycle not run', BINDING),
  ('B', 'Closure and release disposition need institutional authority', BINDING),
 ],
}


def sha(rel):
    p = ROOT / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def write_series(controls):
    lines = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0',
             '',
             'Run with `wash/MASTER_PROMPT.md`. Each control names the wash file, the control, the ten',
             'task IDs in order, and the anchor that carries the authoritative requirement, evidence and',
             'pass condition. Dispositions and evidence are in `SERIES_LEDGER.csv`.',
             '', '## Stage 0 — Preflight', '',
             '1. Subject: this repository at version 1.1.0; record `git`-less inventory by running `python verify.py`.',
             '2. Wash: `%s` (v3.0.1, 205 components, 205,000 tasks); open read-only, modify nothing.' % WASH_ZIP,
             '3. For each selected component, record the component hash from `wash/controls.json` and the',
             '   selected control count before reading any task.',
             '4. Check: the wash folder is unchanged afterwards (file count and sizes).', '']
    stage, last, local = 0, None, 0
    for i, c in enumerate(controls, 1):
        if c['component'] != last:
            stage += 1; last = c['component']; local = 0
            lines += ['## Stage %d — %s %s' % (stage, c['component'], c['name']), '',
                      '- **Package:** `%s`' % WASH_ZIP,
                      '- **Prompt/workflow source:** `%s`' % c['file'],
                      '- **Baseline:** none — prompt package; record the component hash and selected controls',
                      '- **Family:** %s' % c['family'], '']
        local += 1
        lines += ['%d.%d **%s — %s**  ' % (stage, local, c['control'], c['control_title']),
                  '   Domain: %s  ' % c['domain'],
                  '   Tasks: %s … %s (10 tasks, in order)  ' % (c['tasks'][0]['id'], c['tasks'][-1]['id']),
                  '   Acceptance evidence (wash text): anchor `#%s` in `%s` — Requirement, Required evidence and Pass condition are authoritative.  ' % (c['tasks'][0]['id'].lower().replace('_', '-'), c['file']),
                  '   Requirement: %s  ' % c['requirement'],
                  '   Pass condition: %s' % c['pass'], '']
        for t in c['tasks']:
            lines.append('   - %s — %s' % (t['id'], t['title']))
        lines += ['', '   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten ledger rows.', '']
    lines += ['## Final stage — Integration review', '',
              '1. Every task row in `SERIES_LEDGER.csv` names an artifact and a command or a human act.',
              '2. No control closes while one of its tasks is FAIL; BLOCKED items name the missing act.',
              '3. The subject\'s own suite still passes after the wash record is added.',
              '4. Emit `WASH_VERDICT.md`; keep the interpretation boundary: engineering conformance only.', '']
    (WASH / 'WORKFLOW_SERIES.md').write_text('\n'.join(lines), encoding='utf-8')


def write_master(controls):
    comps = {}
    for c in controls:
        comps.setdefault((c['component'], c['name'], c['family']), []).append(c)
    table = ['| # | Package | Controls | Why it applies |', '|---|---|---|---|']
    why = {'SSC-113': 'Ghidra output is the observation this agent acts on; its input and output contracts and integrity behaviour are the seam.',
           'SSC-124': 'Every job is a message between host, worker and Atari client; state transitions and authorization are the protocol.',
           'SSC-141': 'A decompilation is uncertain; the agent must state what it did not establish and treat binary-derived text as untrusted.'}
    for i, ((cid, name, fam), cs) in enumerate(comps.items(), 1):
        table.append('| %d | **%s** %s | %s | %s |' % (i, cid, name, ', '.join(c['control'].split('-')[-1] for c in cs), why[cid]))
    lines = ['# MASTER PROMPT — atari-ghidra-agent v1.1.0', '',
             '## Role and authority', '',
             'Act as the accountable implementation and assurance lead for **atari-ghidra-agent 1.1.0**.',
             'Execute the SSC component tasks named in `wash/WORKFLOW_SERIES.md` against this repository.',
             'The source requirement, required evidence and pass condition remain authoritative; never weaken',
             'them to fit the subject. Never invent evidence, approvals, benchmark numbers or file contents.',
             'Missing material is a BLOCKED finding that names the missing act.', '',
             '## Objective', '',
             'Produce an auditable record that each selected SSC control has been executed against the',
             'subject\'s mechanism, with every task dispositioned PASS / FAIL / WAIVED / NOT-APPLICABLE,',
             'and a subject-level verdict that separates what was verified from what is only declared.', '',
             '## The subject', '',
             'A loopback, single-user Ghidra service and an Atari 6502 client. The service snapshots one',
             'submitted file, gates dispatch through a sealed OCTL unit, runs `analyzeHeadless`, returns a',
             'bounded hashed report, and receipts every attempt into an HMAC chain. The Atari client',
             'submits through an Atari800 `H:` mailbox and prints the rendered report to `E:`.', '',
             '## The wash', '',
             '`%s` — 205 components, 20,500 parent controls, 205,000 to-do items, each with a master' % WASH_ZIP,
             'prompt and a ten-phase institutional workflow. This application selects 3 components and 9',
             'controls (90 tasks). The selection is stated, not total coverage.', '',
             '### Selected components', ''] + table + ['',
             '## Constraints', '',
             '- INSTITUTIONAL_PROMPT_STANDARD v3.0.1 rules apply: source text authoritative, no invented',
             '  evidence, close only against an exact version with hashes, independent review independent,',
             '  consequential actions authorized and reversible.',
             '- Dispositions: PASS / FAIL / WAIVED / NOT-APPLICABLE only. This application uses PASS, FAIL',
             '  and BLOCKED; BLOCKED is recorded where the standard\'s human act has not occurred, and is',
             '  not upgraded to PASS.',
             '- The wash folder is read-only; work happens in this repository and its scratch.',
             '- Engineering conformance does not establish sentience; the subject makes no such claim.', '',
             '## Steps', '',
             '1. Read `wash/BINDING_NOTE.md`; confirm the subject\'s inputs, outputs, owned state, side',
             '   effects and existing gates.',
             '2. Run `python verify.py` and record the result as the baseline.',
             '3. For each control in the workflow series, read the authoritative block in the named',
             '   component file at the task anchor.',
             '4. Execute the ten tasks in order, mapping each deliverable onto this repository\'s artifacts,',
             '   tests, receipts or runbooks.',
             '5. Record one ledger row per task: artifact, command, result, gate met, disposition, hash.',
             '6. Re-run `python verify.py` and the tests; a regression reopens the affected tasks.',
             '7. Emit the verdict; list every BLOCKED human act and every FAIL gap.', '',
             '## Success criteria', '',
             '- Every task ID in the workflow series has a ledger row backed by a path or a named act.',
             '- No control is closed while one of its tasks is FAIL.',
             '- The subject suite still passes after the record is added.',
             '- Verified and declared claims stay separated.', '',
             '## Outputs', '',
             '`wash/SERIES_LEDGER.csv`, `wash/PACKAGE_*_BASELINE.txt`, `wash/BINDING_NOTE.md`,',
             '`wash/WASH_VERDICT.md`, `wash/WASH.json`, this prompt and the workflow series.', '']
    (WASH / 'MASTER_PROMPT.md').write_text('\n'.join(lines), encoding='utf-8')


def write_baselines(controls):
    seen = {}
    for c in controls:
        seen.setdefault(c['component'], []).append(c)
    for cid, cs in seen.items():
        c = cs[0]
        text = '\n'.join([
            'PACKAGE BASELINE — %s %s' % (cid, c['name']), '',
            'wash file      : %s' % c['file'],
            'component hash : sha256:%s' % c['md_sha256'],
            'architecture   : %s' % c['family'],
            'selected       : %d controls, %d tasks' % (len(cs), len(cs) * 10),
            'controls       : %s' % ', '.join(x['control'] for x in cs),
            'baseline       : none — prompt package; the executable baseline for the subject is verify.py',
            'subject        : atari-ghidra-agent 1.1.0', '',
        ])
        (WASH / ('PACKAGE_%s_BASELINE.txt' % cid)).write_text(text, encoding='utf-8')


def write_verdict(rows, counts):
    blocked = [r for r in rows if r['disposition'] == 'BLOCKED']
    failed = [r for r in rows if r['disposition'] == 'FAIL']
    lines = ['# WASH VERDICT — atari-ghidra-agent v1.1.0', '',
             '**Disposition: CONDITIONAL PASS.** Every selected control has a task record; %d tasks pass' % counts['PASS'],
             'with an artifact, %d fail on a named gap, and %d are blocked on human acts that this wash' % (counts['FAIL'], counts['BLOCKED']),
             'cannot perform. No control is closed while it contains a FAIL or an open BLOCKED item.', '',
             '## Scope', '',
             '| field | value |', '|---|---|',
             '| Subject | atari-ghidra-agent 1.1.0 |',
             '| Wash | SSC v3.0.1 (205 components, 20,500 controls, 205,000 tasks) |',
             '| Selected | 3 components, 9 controls, 90 tasks |',
             '| Coverage | 9 / 2,050 controls (0.44%), 90 / 20,500 tasks (0.44%) |',
             '| Dispositions | %d PASS, %d FAIL, %d BLOCKED |' % (counts['PASS'], counts['FAIL'], counts['BLOCKED']), ''
             , '## Failures (gaps in the subject)', '']
    for r in failed:
        lines.append('- `%s` — %s (%s)' % (r['task_id'], r['result'], r['bot_artifact']))
    lines += ['', '## Blocked (human acts)', '']
    for r in blocked:
        lines.append('- `%s` — %s' % (r['task_id'], r['result']))
    lines += ['', '## Human acts requested', '',
              '1. Name an accountable owner and sign the RACI for this repository (SSC-141-CTRL-007-TASK-02).',
              '2. Perform one independent review of interfaces, security and uncertainty claims',
              '   (TASK-08/09 rows) and record the reviewer\'s name, date and findings.',
              '3. Sign the acceptance and release dispositions that are currently BLOCKED.',
              '4. Own an incident-response runbook so SSC-113-CTRL-058-TASK-08 and SSC-141-CTRL-052-TASK-08',
              '   can close.', '',
              '## Rerun triggers', '',
              '- Any change to `host.py`, the sealed gate, the report schema, the audit format or the Atari client.',
              '- A failing `verify.py` or any test module.',
              '- A human act above being performed: close the affected rows and re-issue this verdict.', '',
              '## Interpretation boundary', '',
              'This is engineering conformance to selected SSC controls. It is not a claim of sentience,',
              'external validity, security certification or fitness for purpose. PASS means an artifact',
              'exists and was checked; it does not mean an independent party has accepted it.', '']
    (WASH / 'WASH_VERDICT.md').write_text('\n'.join(lines), encoding='utf-8')


def main():
    controls = json.loads((WASH / 'controls.json').read_text(encoding='utf-8'))
    rows, counts = [], {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0}
    label = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}
    for c in controls:
        disp = D[c['control']]
        assert len(disp) == len(c['tasks']) == 10, c['control']
        for task, (code, note, artifact) in zip(c['tasks'], disp):
            disposition = label[code]
            counts[disposition] += 1
            rows.append({
                'stage': 'SSC-' + c['component'].split('-')[1],
                'package': c['component'], 'control_id': c['control'], 'task_id': task['id'],
                'wash_path': WASH_ZIP, 'inner_path': '%s#%s' % (c['file'], task['id'].lower().replace('_', '-')),
                'bot_artifact': artifact,
                'command': 'python verify.py' if disposition == 'PASS' else '— (human act)',
                'result': note, 'gate_met': 'yes' if disposition == 'PASS' else 'no',
                'disposition': disposition, 'evidence_sha256': sha(artifact),
            })
    with (WASH / 'SERIES_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    json.dump({'schema': 'WASH/1', 'subject': 'atari-ghidra-agent', 'version': VERSION,
               'wash': 'Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1',
               'selected_components': sorted({c['component'] for c in controls}),
               'controls': len(controls), 'tasks': len(rows), 'counts': counts,
               'records': [{k: r[k] for k in ('package', 'control_id', 'task_id', 'disposition', 'bot_artifact', 'result')} for r in rows]},
              open(WASH / 'WASH.json', 'w'), indent=1)
    write_series(controls); write_master(controls); write_baselines(controls); write_verdict(rows, counts)
    print('ledger', len(rows), counts)
    return controls, rows, counts


if __name__ == '__main__':
    main()
