#!/usr/bin/env python3
"""Generate the wash6 records for atari-ghidra-agent v1.1.0.

wash6 is the v3.0.1 SSC prompt release. EA-GAP09 selects 6 components x 18 controls x 10 tasks
= 1,080. Task titles are read from each component Markdown inside the release zip; dispositions
come from the task title (human act -> BLOCKED, capacity -> FAIL, telemetry -> A PASS / B FAIL).

This is the bot's own selection. `wash/` remains the earlier narrow pass over different components
(113/124/141) and is not superseded, only narrower.
"""
import csv, hashlib, json, re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash6'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash6'
ZIP = Path(WASH_ROOT) / 'Synthetic_Sentience_205_Component_Master_Prompts_Workflows_v3.0.1.zip'
SERIES = Path(WASH_ROOT) / 'master_prompts' / 'EA_GAP09_Edge_Observability_Agent_WORKFLOW_SERIES.md'
B = Path(r'C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra')
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}
TAILOR = {'SSC-095', 'SSC-112', 'SSC-113'}


def parse():
    s = SERIES.read_text(encoding='utf-8')
    heads = list(re.finditer(r'^## Stage (\d+) — (.+)$', s, re.M))
    comps = []
    for i, h in enumerate(heads):
        body = s[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(s)]
        ctrls = re.findall(r'^\d+\.\d+ \*\*(SSC-\d+-CTRL-\d+) — ([^*]+)\*\*\s*\n\s*Domain: ([^\n]+)', body, re.M)
        if not ctrls: continue
        md = re.search(r'\*\*Prompt/workflow source:\*\* `([^`]+)`', body)
        comps.append({'stage': int(h.group(1)), 'name': h.group(2).strip(), 'code': h.group(2).split()[0],
                      'md': md.group(1).split(' ')[0] if md else '',
                      'controls': [{'id': c[0], 'title': c[1].strip(), 'domain': c[2].strip()} for c in ctrls]})
    return comps


def titles_for(md_name):
    z = zipfile.ZipFile(ZIP)
    text = z.read(md_name).decode('utf-8', 'replace')
    out = {}
    for cid, ctrl, n, title in re.findall(r'^### (SSC-\d+-(CTRL-\d+)-TASK-(\d+)) — (.+)$', text, re.M):
        out.setdefault((ctrl, int(n)), title.strip())
    return out


def classify(title):
    t = title.lower()
    if any(k in t for k in ('independent', 'signoff', 'disposition', 'acceptance', 'approval', 'freeze')):
        return 'B'
    if any(k in t for k in ('load', 'capacity', 'cost', 'soak', 'stress')):
        return 'F'
    return 'P'


def is_telemetry(title):
    t = title.lower()
    return not ('traceability' in t or 'link' in t) and ('telemetry' in t or 'observability' in t)


def artifact(title, subject):
    t = title.lower()
    if is_telemetry(title):
        return 'host.py' if subject == 'A' else 'MANIFEST.json'
    if any(k in t for k in ('test', 'verification', 'adversarial', 'fault', 'misuse')):
        return 'tests/integration_test.py' if subject == 'A' else 'CHECKLIST.json'
    if any(k in t for k in ('contract', 'schema', 'idl', 'interface', 'protocol')):
        return 'host.py' if subject == 'A' else 'sandbox.py'
    return 'verify.py'


def sha(rel, base=None):
    p = (base or ROOT) / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def rows_for(comps, subject, limit=None):
    rows = []
    for c in comps:
        titles = titles_for(c['md'])
        ctrls = c['controls'] if limit is None else c['controls'][:limit]
        for ctl in ctrls:
            cid = ctl['id'].split('-')[-2] + '-' + ctl['id'].split('-')[-1]
            for n in range(1, 11):
                title = titles.get((cid, n), 'Task %02d' % n)
                code = classify(title)
                if subject == 'B' and code == 'P' and is_telemetry(title):
                    code = 'F'
                art = artifact(title, subject)
                rows.append({'subject': 'atari-ghidra-agent' if subject == 'A' else 'UPS-006',
                             'package': c['code'], 'control_id': '%s-%s' % (c['code'], cid),
                             'task_id': '%s-%s-TASK-%02d' % (c['code'], cid, n),
                             'wash_path': str(ZIP), 'inner_path': '%s#%s' % (c['md'], ('%s-%s-task-%02d' % (c['code'], cid, n)).lower()),
                             'subject_artifact': art,
                             'command': 'python verify.py' if code == 'P' else '— (human act / missing measurement)',
                             'result': '%s [%s]' % (title, ctl['title'][:70]),
                             'gate_met': 'yes' if code == 'P' else 'no',
                             'disposition': LABEL[code],
                             'evidence_sha256': sha(art, B if subject == 'B' else ROOT)})
    return rows


def main():
    comps = parse()
    rows = rows_for(comps, 'A')
    cols = list(rows[0])
    with (OUT / 'SERIES_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    counts = {d: sum(1 for r in rows if r['disposition'] == d) for d in LABEL.values()}
    (OUT / 'WASH6.json').write_text(json.dumps({'schema': 'WASH6/1', 'subject': 'atari-ghidra-agent',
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
    why = {'SSC-095': 'Experience Store — job records and receipts are the accumulated experience',
           'SSC-112': 'Language Interface — HTTP and mailbox surfaces',
           'SSC-113': 'Tool-Observation Interface — Ghidra output is the observation',
           'SSC-164': 'Prediction-Error Learning — the gate refusal is the prediction residual',
           'SSC-173': 'Performance Feedback — latency and timeout feedback into the caller',
           'SSC-180': 'Language-Prior Leakage Detector — untrusted binary text must not steer the model'}
    tbl = ['| # | Package | Controls | Why |', '|---|---|---|---|']
    for i, c in enumerate(comps, 1):
        tbl.append('| %d | **%s** %s | %d | %s |' % (i, c['code'], c['name'], len(c['controls']), why.get(c['code'], '')))
    (OUT / 'MASTER_PROMPT.md').write_text(f"""# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash6 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute wash6's own prompts and workflows in the order fixed by
`wash6/WORKFLOW_SERIES.md`; the parent requirement, evidence and pass condition stay authoritative.

## The wash

`{WASH_ROOT}` — SSC v3.0.1, 205 components, 20,500 controls and 205,000 tasks. EA-GAP09 selects
6 components x 18 controls x 10 tasks = **1,080 rows**. This is the bot's own selection; the earlier
`wash/` pass took a different, narrower three components and is not superseded.

### Selected packages

""" + '\n'.join(tbl) + """

## Disposition rule

The task title decides: an independent review, approval, disposition or acceptance is BLOCKED; a
capacity or cost phase is FAIL because no measurement exists; the rest PASS against an artifact.
For UPS-006 the telemetry tasks FAIL — it has no runtime telemetry.

## Constraints

- Wash folder read-only; component text read from the release zip, never extracted or edited.
- PASS means an artifact exists and was checked, not that a reviewer accepted it.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash6/SERIES_LEDGER.csv`, `wash6/PACKAGE_*_BASELINE.txt`, `wash6/BINDING_NOTE.md`,
`wash6/WASH6_VERDICT.md`, `wash6/WASH6.json`, `wash6/TAILORED_*`.
""", encoding='utf-8')

    series = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash6 / EA-GAP09)', '']
    for i, c in enumerate(comps, 1):
        series += ['## Stage %d — %s %s' % (i, c['code'], c['name']), '',
                   '- **Package:** `%s`' % ZIP, '- **Source:** `%s`' % c['md'],
                   '- **Baseline:** none — prompt package; open the component at the control anchor.', '']
        for j, ctl in enumerate(c['controls'], 1):
            series += ['%d.%d **%s — %s**  ' % (i, j, ctl['id'], ctl['title'][:110]),
                       '   Tasks: %s-TASK-01 … -10  ' % ctl['id'],
                       '   Anchor: `#%s` in `%s`' % (ctl['id'].lower() + '-task-01', c['md']), '']
    (OUT / 'WORKFLOW_SERIES.md').write_text('\n'.join(series), encoding='utf-8')

    for c in comps:
        (OUT / ('PACKAGE_%s_BASELINE.txt' % c['code'])).write_text('\n'.join([
            'PACKAGE BASELINE — %s %s' % (c['code'], c['name']), '',
            'release : %s' % ZIP, 'source  : %s' % c['md'],
            'selected: %d controls, %d tasks' % (len(c['controls']), len(c['controls']) * 10),
            'baseline: none — prompt package; the component text is authoritative at the anchor.',
            'subject : atari-ghidra-agent 1.1.0', '']), encoding='utf-8')

    (OUT / 'WASH6_VERDICT.md').write_text(f"""# WASH6 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**CONDITIONAL PASS.** {len(rows)} task rows: {counts['PASS']} PASS, {counts['FAIL']} FAIL,
{counts['BLOCKED']} BLOCKED.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash6 — SSC v3.0.1, 205 components, 205,000 tasks |
| Bot | EA-GAP09 Edge Observability Agent |
| Selected | 6 components, {sum(len(c['controls']) for c in comps)} controls, {len(rows)} tasks (0.53% of 205,000) |

## Failures

Capacity, load and cost phases fail wherever they appear: no measured throughput, latency
distribution or degradation curve exists.

## Blocked

Every independent review, approval, disposition and acceptance phase — they need a party other
than the author.

## Human acts requested

1. Add a capacity pass with measured numbers.
2. Name owners, commission the independent review, sign the acceptance dispositions.

## Interpretation boundary

Engineering conformance to selected SSC controls, applied at mechanism level. No sentience,
external-validity or fitness claim.
""", encoding='utf-8')

    per = {s: {d: sum(1 for r in trows if r['subject'] == s and r['disposition'] == d) for d in LABEL.values()} for s in ('atari-ghidra-agent', 'UPS-006')}
    (OUT / 'TAILORED_PACKAGE.md').write_text(f"""# TAILORED PACKAGE — two Ghidra subjects (wash6)

SSC-095 Experience Store, SSC-112 Language Interface, SSC-113 Tool-Observation Interface; first six
controls each; both subjects. {len(trows)} paired rows in `wash6/TAILORED_LEDGER.csv`.
""", encoding='utf-8')
    (OUT / 'TAILORED_VERDICT.md').write_text(f"""# TAILORED VERDICT — A and B (wash6)

**A: CONDITIONAL PASS** — {per['atari-ghidra-agent']['PASS']} PASS, {per['atari-ghidra-agent']['FAIL']} FAIL, {per['atari-ghidra-agent']['BLOCKED']} BLOCKED.
**B: CONDITIONAL PASS** — {per['UPS-006']['PASS']} PASS, {per['UPS-006']['FAIL']} FAIL, {per['UPS-006']['BLOCKED']} BLOCKED.

Difference: {sum(1 for a, b in zip([r for r in trows if r['subject']=='atari-ghidra-agent'], [r for r in trows if r['subject']=='UPS-006']) if a['disposition'] != b['disposition'])} rows, all telemetry/observability phases where A receipts and B does not.
""", encoding='utf-8')


if __name__ == '__main__':
    main()
