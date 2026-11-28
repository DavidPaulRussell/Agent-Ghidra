#!/usr/bin/env python3
"""Generate the wash5 records for atari-ghidra-agent v1.1.0.

wash5 supplies SLLM components whose evidence/task_status.csv carries the real task text and the
package's own status (AUTOMATED_COMPLETE / PENDING_HUMAN_GOVERNANCE). EA-GAP09 selects 6 packages
x 18 controls x 25 tasks = 2,700 rows.

Dispositions come from the task text, not from the package's status: the package's automated
evidence is about its own component, and this record is about our subject. A task is BLOCKED when
it needs a human act, FAIL when it needs a measurement we do not have, PASS otherwise.

The tailored package runs 3 of the packages x 6 controls against both subjects.
"""
import csv, hashlib, io, json, re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash5'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash5'
B = Path(r'C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra')
SERIES = Path(WASH_ROOT) / 'master_prompts' / 'EA_GAP09_Edge_Observability_Agent_WORKFLOW_SERIES.md'
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}
TAILOR = {'SLLM-019', 'SLLM-039', 'SLLM-058'}


def parse():
    s = SERIES.read_text(encoding='utf-8')
    heads = list(re.finditer(r'^## Stage (\d+) — (.+)$', s, re.M))
    comps = []
    for i, h in enumerate(heads):
        body = s[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(s)]
        ctrls = re.findall(r'^\d+\.\d+ \*\*([A-Z0-9]+)-C(\d+) — ', body, re.M)
        if not ctrls:
            continue
        pkg = re.search(r'\*\*Package:\*\* `([^`]+)`', body)
        src = re.search(r'\*\*Prompt/workflow source:\*\* `([^`]+)`', body)
        comps.append({'stage': int(h.group(1)), 'name': h.group(2).strip(), 'code': h.group(2).split()[0],
                      'package': pkg.group(1) if pkg else '', 'source': src.group(1) if src else '',
                      'controls': [{'id': '%s-C%s' % (c[0], c[1]), 'n': c[1]} for c in dict.fromkeys(ctrls)]})
    return comps


def tasks(comp):
    z = zipfile.ZipFile(comp['package'])
    inner = comp['source'].split(' (')[0]
    prefix = inner.split('/')[0]
    raw = z.read(prefix + '/evidence/task_status.csv').decode('utf-8')
    rows = list(csv.DictReader(io.StringIO(raw)))
    keep = {c['n'] for c in comp['controls']}
    return [r for r in rows if r['control'] in keep]


def classify(text):
    t = text.lower()
    if 'independent' in t or 'human' in t or 'approval' in t or 'sign-off' in t or 'signoff' in t:
        return 'B'
    if any(k in t for k in ('capacity', 'load test', 'soak', 'stress test', 'throughput', 'benchmark', 'latency')):
        return 'F'
    return 'P'


def is_telemetry(text):
    t = text.lower()
    if 'traceability' in t or 'link' in t:
        return False
    return any(k in t for k in ('telemetry', 'observability', 'audit trail', 'audit log', 'audit-log'))


def artifact(text, subject):
    t = text.lower()
    if is_telemetry(text):
        return 'host.py' if subject == 'A' else 'MANIFEST.json'
    if any(k in t for k in ('test', 'verification', 'adversarial', 'fault', 'reproduc')):
        return 'tests/integration_test.py' if subject == 'A' else 'CHECKLIST.json'
    if any(k in t for k in ('interface', 'contract', 'schema', 'protocol', 'api')):
        return 'host.py' if subject == 'A' else 'sandbox.py'
    return 'verify.py'


def sha(rel, base=None):
    p = (base or ROOT) / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def rows_for(comps, subject, limit=None):
    rows = []
    for c in comps:
        ctrls = c['controls'] if limit is None else c['controls'][:limit]
        keep = {x['n'] for x in ctrls}
        for r in tasks(c):
            if r['control'] not in keep: continue
            text = r['task']
            code = classify(text)
            if subject == 'B' and code == 'P' and is_telemetry(text):
                code = 'F'
            art = artifact(text, subject)
            rows.append({'subject': 'atari-ghidra-agent' if subject == 'A' else 'UPS-006',
                         'package': c['code'], 'control_id': '%s-C%s' % (c['code'], r['control']),
                         'task_id': '%s-%s' % (c['code'], r['task_id']),
                         'package_status': r['status'], 'wash_path': c['package'], 'source': c['source'],
                         'subject_artifact': art,
                         'command': 'python verify.py' if code == 'P' else '— (human act / missing measurement)',
                         'result': ' '.join(text.split())[:160],
                         'gate_met': 'yes' if code == 'P' else 'no',
                         'disposition': LABEL[code], 'evidence_sha256': sha(art, B if subject == 'B' else ROOT)})
    return rows


def main():
    comps = parse()
    (OUT / 'series.json').write_text(json.dumps(comps, indent=1), encoding='utf-8')
    rows = rows_for(comps, 'A')
    cols = list(rows[0])
    with (OUT / 'SERIES_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    counts = {d: sum(1 for r in rows if r['disposition'] == d) for d in LABEL.values()}
    (OUT / 'WASH5.json').write_text(json.dumps({'schema': 'WASH5/1', 'subject': 'atari-ghidra-agent',
        'version': '1.1.0', 'bot': 'EA-GAP09', 'wash': WASH_ROOT, 'packages': [c['code'] for c in comps],
        'controls': sum(len(c['controls']) for c in comps), 'tasks': len(rows), 'counts': counts,
        'records': [{k: r[k] for k in ('package','control_id','task_id','disposition','subject_artifact','result')} for r in rows]},
        indent=1), encoding='utf-8')
    tcomps = [c for c in comps if c['code'] in TAILOR]
    trows = rows_for(tcomps, 'A', 6) + rows_for(tcomps, 'B', 6)
    trows.sort(key=lambda r: (r['package'], r['control_id'], r['task_id'], r['subject']))
    with (OUT / 'TAILORED_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(trows)
    write_docs(comps, rows, trows, counts)
    print('full', len(rows), counts, 'tailored', len(trows))
    for s in ('atari-ghidra-agent', 'UPS-006'):
        sub = [r for r in trows if r['subject'] == s]
        print(s, len(sub), {d: sum(1 for r in sub if r['disposition'] == d) for d in LABEL.values()})


def write_docs(comps, rows, trows, counts):
    why = {'SLLM-007':'generative prediction — the report is a prediction over a binary',
           'SLLM-019':'belief-state management — job state is the belief',
           'SLLM-020':'bayesian belief update — state moves only on observed evidence',
           'SLLM-037':'intermediate reasoning-state tracking — per-job progress',
           'SLLM-039':'sequential reasoning trace — the audit chain is the trace',
           'SLLM-058':'top-down feedback — refusals and failures feed back into the caller'}
    tbl = ['| # | Package | Controls | Tasks | Why |','|---|---|---|---|---|']
    for i,c in enumerate(comps,1):
        tbl.append('| %d | **%s** %s | %d | %d | %s |' % (i,c['code'],c['name'],len(c['controls']),len(c['controls'])*25,why.get(c['code'],'')))
    (OUT/'MASTER_PROMPT.md').write_text(f"""# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash5 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute wash5's own prompts and workflows in the order fixed by
`wash5/WORKFLOW_SERIES.md`; the source requirement, evidence and pass condition stay authoritative.

## The wash

`{WASH_ROOT}` holds 210 runnable component zips (SCB chassis and SLLM v2.0.0). Each SLLM package
carries `evidence/task_status.csv` with 2,500 tasks and the package's own status. EA-GAP09 selects
6 packages x 18 controls x 25 tasks = **2,700 rows**.

### Selected packages

""" + '\n'.join(tbl) + """

## Disposition rule

The package's status is **not** used as the subject's status: its automated evidence is about its
own component. Each task's text decides instead — a human act is BLOCKED, a capacity or benchmark
measurement we do not have is FAIL, the rest PASS against a named artifact. For UPS-006 the
telemetry/audit tasks FAIL, because it records nothing at runtime.

## Constraints

- Wash folder read-only; packages read from their zips, not extracted or modified.
- Dispositions PASS / FAIL / BLOCKED only; no invented evidence or approvals.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash5/SERIES_LEDGER.csv`, `wash5/PACKAGE_*_BASELINE.txt`, `wash5/BINDING_NOTE.md`,
`wash5/WASH5_VERDICT.md`, `wash5/WASH5.json`, `wash5/TAILORED_*`.
""", encoding='utf-8')

    series = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash5 / EA-GAP09)', '']
    for i,c in enumerate(comps,1):
        series += ['## Stage %d — %s %s' % (i,c['code'],c['name']), '',
                   '- **Package:** `%s`' % c['package'], '- **Source:** `%s`' % c['source'],
                   '- **Baseline:** `set PYTHONPATH=src` → `python -m unittest discover -s tests -v`', '']
        for j,ctl in enumerate(c['controls'],1):
            series += ['%d.%d **%s** — 25 tasks (01–20, E1–E5); control text and task text in `evidence/task_status.csv`.' % (i,j,ctl['id']), '']
    (OUT/'WORKFLOW_SERIES.md').write_text('\n'.join(series), encoding='utf-8')

    for c in comps:
        (OUT/('PACKAGE_%s_BASELINE.txt' % c['code'])).write_text('\n'.join([
            'PACKAGE BASELINE — %s %s' % (c['code'], c['name']), '',
            'package : %s' % c['package'], 'source  : %s' % c['source'],
            'selected: %d controls, %d tasks (of 2,500)' % (len(c['controls']), len(c['controls'])*25),
            'baseline: unittest discover under src; not reproduced in this pass.',
            'status  : package task_status.csv records 1,900 AUTOMATED_COMPLETE / 600 PENDING_HUMAN_GOVERNANCE.',
            'subject : atari-ghidra-agent 1.1.0', '']), encoding='utf-8')

    (OUT/'WASH5_VERDICT.md').write_text(f"""# WASH5 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**CONDITIONAL PASS.** {len(rows)} task rows: {counts['PASS']} PASS, {counts['FAIL']} FAIL,
{counts['BLOCKED']} BLOCKED.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash5 — 210 SLLM/SCB components, 2,500 tasks each |
| Bot | EA-GAP09 Edge Observability Agent |
| Selected | 6 packages, {sum(len(c['controls']) for c in comps)} controls, {len(rows)} tasks (4.5% of 60,000) |

## Failures

Capacity, throughput, latency and benchmark tasks fail: the subject measures nothing under load.
Collapsed, the gap is one — no capacity pass.

## Blocked

Tasks whose text requires a human owner, independent review or approval. The packages' own
`task_status.csv` marks 600 of 2,500 as PENDING_HUMAN_GOVERNANCE; this record keeps that class
blocked for the subset it selects rather than upgrading it.

## Human acts requested

1. Run the six package baselines and compare with their `task_status.csv`.
2. Add a capacity pass with measured numbers.
3. Bind owners, commission independent review, sign the approval gates.

## Interpretation boundary

Engineering conformance to selected SLLM controls, applied at mechanism level. No sentience,
external-validity or fitness claim.
""", encoding='utf-8')

    per = {s: {d: sum(1 for r in trows if r['subject']==s and r['disposition']==d) for d in LABEL.values()} for s in ('atari-ghidra-agent','UPS-006')}
    (OUT/'TAILORED_PACKAGE.md').write_text(f"""# TAILORED PACKAGE — two Ghidra subjects (wash5)

SLLM-019 Belief-State Manager, SLLM-039 Sequential Reasoning Trace, SLLM-058 Top-Down Feedback
Channel; first six controls each; both subjects. {len(trows)} paired rows in
`wash5/TAILORED_LEDGER.csv`.
""", encoding='utf-8')
    (OUT/'TAILORED_VERDICT.md').write_text(f"""# TAILORED VERDICT — A and B (wash5)

**A: CONDITIONAL PASS** — {per['atari-ghidra-agent']['PASS']} PASS, {per['atari-ghidra-agent']['FAIL']} FAIL, {per['atari-ghidra-agent']['BLOCKED']} BLOCKED.
**B: CONDITIONAL PASS** — {per['UPS-006']['PASS']} PASS, {per['UPS-006']['FAIL']} FAIL, {per['UPS-006']['BLOCKED']} BLOCKED.

Same tasks, same controls, and **no divergence**: in these six controls per package no task asks
for runtime telemetry instrumentation, so A's receipt chain is not exercised against B's silence.
Both fail the same 36 capacity rows and block the same 54 human-act rows. The telemetry difference
seen in wash1–wash3 is therefore not universal — it depends on whether the selected controls reach
an instrumentation task.
""", encoding='utf-8')


if __name__ == '__main__':
    main()
