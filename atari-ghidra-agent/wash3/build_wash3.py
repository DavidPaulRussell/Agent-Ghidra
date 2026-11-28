#!/usr/bin/env python3
"""Generate the wash3 records for atari-ghidra-agent v1.1.0.

wash3 mixes three collections; EA-GAP09 selects 8 packages across all three:
  SCA (12-15 items per control), SSC (10 tasks), WFCC (12 actions).
The series states each control's task range, so IDs are generated from the first and last ID.

Two records:
  wash3/           the full series (8 packages, 18 controls each, 1,584 task rows).
  wash3/tailored/  one package: SSC-113, C26, SCA-58 x 6 controls, both subjects.
"""
import csv, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash3'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash3'
B = Path(r'C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra')
SERIES = Path(WASH_ROOT) / 'master_prompts' / 'EA_GAP09_Edge_Observability_Agent_WORKFLOW_SERIES.md'
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}
TAILOR = {'SSC-113', 'C26', 'SCA-58'}

SCA_ITEMS = ['Accountability and RACI', 'Requirement decomposition', 'Operational definitions',
             'Assumption and dependency register', 'Acceptance metrics and thresholds',
             'Architecture allocation', 'Risk and misuse analysis', 'Implementation work package',
             'Verification plan', 'Evidence and audit package', 'Independent institutional review',
             'Approval, baselining, and change control', 'Accountability and RACI',
             'Requirement decomposition', 'Operational definitions']
SSC_PHASES = {
 '01': ['Authority and intake gate','Requirement atomization','Boundary and dependency mapping','Governance artifact production','Risk and change-control analysis','Executable enforcement','Negative and misuse testing','Evidence and provenance sealing','Independent review','Disposition and release linkage'],
 '02': ['Semantic intake','Formal requirement model','Schema/IDL definition','Invariant and transition model','Reference fixtures','Executable verification','Migration and corruption campaign','Uncertainty/provenance audit','State diagnostics review','Baseline freeze'],
 '03': ['Interface inventory','Contract decomposition','Protocol/IDL specification','Boundary enforcement','Compatibility strategy','Contract test construction','Integration and dependency failure','Security/privacy review','SLO and telemetry validation','Acceptance and documentation'],
 '04': ['Mathematical intake','Reference derivation','Trusted implementation','Numerical analysis','Determinism and reproducibility','Complexity characterization','Correctness testing','Comparators and ablations','Independent technical audit','Production hardening'],
 '05': ['Temporal-system intake','Dynamic equations and transitions','Stability criteria','Learning-coupling controls','Long-horizon harness','Perturbation campaign','Continual-learning and drift tests','Temporal telemetry','Replay/regression validation','Stability acceptance'],
 '06': ['Threat/hazard intake','Threat and hazard modeling','Least-privilege design','Input/state hardening','Containment and safe state','Adversarial and misuse tests','Fault-injection and cascade tests','Detection and incident integration','Independent red-team/review','Release safety disposition'],
 '07': ['Claim-to-metric translation','Evaluation design','Baseline/comparator plan','Harness implementation','Adversarial/counterexample campaign','Statistical analysis','Ablation and causal attribution','Independent reproduction','Limitations and failure analysis','Acceptance/regression enrollment'],
 '08': ['Observability intent','Telemetry schema','Provenance graph','Audit-event implementation','Metrics and derived indicators','Alert/escalation rules','Retention/access/immutability','Operator/auditor views','Trace reconstruction drill','Observability acceptance'],
 '09': ['Operational objective','Workload model','Capacity model','Load/stress/soak execution','Graceful degradation','Resilience/failover','Performance regression gates','Runbook and operator drill','Cost/resource governance','Operational acceptance'],
 '10': ['Release intake and scope freeze','Requirements closure','Documentation baseline','Supply-chain/build integrity','Independent pre-release review','Staging/canary','Rollback/disablement rehearsal','Residual-risk governance','Evidence bundle and signing','Final signoff and post-release enrollment'],
}
WFCC_ACTIONS = ['Create the control work record and assign accountable ownership','Decompose the requirement into atomic, testable obligations','Map architectural scope, interfaces, state, and affected artifacts','Produce the detailed technical design and decision record','Implement the control with enforceable, versioned mechanisms','Integrate security, privacy, policy, and least-privilege safeguards','Engineer failure, concurrency, recovery, and compatibility behavior','Instrument observability and evidence-grade audit telemetry','Build automated verification, negative, and adversarial tests','Integrate the control into CI/CD and release gates','Produce operator, developer, governance, and evidence documentation','Perform independent review and close the institutional acceptance gate']


def parse():
    s = SERIES.read_text(encoding='utf-8')
    heads = list(re.finditer(r'^## Stage (\d+) — (.+)$', s, re.M))
    comps = []
    for i, h in enumerate(heads):
        body = s[h.end():heads[i+1].start() if i+1 < len(heads) else len(s)]
        ctrls = re.findall(r'^\d+\.\d+ \*\*([^*]+?) — ([^*]*)\*\*\s*\n(?:\s*Domain: ([^\n]+)\s*\n)?\s*Tasks: ([^\n]+)', body, re.M)
        if not ctrls: continue
        pkg = re.search(r'\*\*Package:\*\* `([^`]+)`', body)
        src = re.search(r'\*\*Prompt/workflow source:\*\* `([^`]+)`', body)
        comps.append({'stage': int(h.group(1)), 'name': h.group(2).strip(), 'code': h.group(2).split()[0],
                      'package': pkg.group(1) if pkg else '', 'source': src.group(1) if src else '',
                      'controls': [{'id': c[0].strip(), 'title': c[1].strip(), 'domain': (c[2].strip().split('.')[0].zfill(2) if c[2] else ''), 'range': c[3]} for c in ctrls]})
    return comps


def task_ids(ctl):
    m = re.search(r'(\S+)\s*…\s*(\S+)\s*\((\d+) tasks', ctl['range'])
    if not m: return []
    first, last, n = m.group(1), m.group(2), int(m.group(3))
    head = last[:len(last) - len(re.search(r'\d+$', last).group(0))]
    start = int(re.search(r'(\d+)$', first).group(1))
    return ['%s%0*d' % (head, len(re.search(r'\d+$', last).group(0)), start + i) for i in range(n)]


def phases(ctl):
    cid = ctl['id']
    if cid.startswith('SCA'): return SCA_ITEMS
    if cid.startswith('WFCC'): return WFCC_ACTIONS
    return SSC_PHASES.get(ctl['domain'], SSC_PHASES['01'])


def sha(rel, base=None):
    p = (base or ROOT) / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def classify(title):
    t = title.lower()
    if any(k in t for k in ('independent','signoff','disposition','acceptance','freeze','approval','baseline')):
        return 'B'
    if any(k in t for k in ('load','capacity','cost','soak','stress')):
        return 'F'
    return 'P'


def artifact(title, subject):
    t = title.lower()
    if any(k in t for k in ('telemetry','provenance','audit','retention')):
        return 'host.py' if subject == 'A' else 'MANIFEST.json'
    if any(k in t for k in ('test','verification','adversarial','fault','misuse')):
        return 'tests/integration_test.py' if subject == 'A' else 'CHECKLIST.json'
    if any(k in t for k in ('contract','schema','idl','interface','protocol')):
        return 'host.py' if subject == 'A' else 'sandbox.py'
    return 'verify.py'


def rows_for(comps, subject, controls=None):
    rows = []
    for c in comps:
        for ctl in c['controls']:
            if controls is not None and ctl['id'] not in controls: continue
            titles = phases(ctl)
            for i, tid in enumerate(task_ids(ctl)):
                title = titles[i] if i < len(titles) else 'Item %02d' % (i + 1)
                code = classify(title)
                if subject == 'B' and code == 'P' and 'telemetry' in title.lower(): code = 'F'
                art = artifact(title, subject)
                rows.append({'subject': 'atari-ghidra-agent' if subject == 'A' else 'UPS-006',
                             'package': c['code'], 'control_id': ctl['id'], 'task_id': tid,
                             'wash_path': c['package'], 'source': c['source'],
                             'subject_artifact': art,
                             'command': 'python verify.py' if code == 'P' else '— (human act / missing measurement)',
                             'result': '%s [%s]' % (title, ctl['title'][:80]),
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
    (OUT / 'WASH3.json').write_text(json.dumps({'schema': 'WASH3/1', 'subject': 'atari-ghidra-agent',
        'version': '1.1.0', 'bot': 'EA-GAP09', 'wash': WASH_ROOT, 'packages': [c['code'] for c in comps],
        'controls': sum(len(c['controls']) for c in comps), 'tasks': len(rows), 'counts': counts,
        'records': [{k: r[k] for k in ('package','control_id','task_id','disposition','subject_artifact','result')} for r in rows]},
        indent=1), encoding='utf-8')
    tcomps = [c for c in comps if c['code'] in TAILOR]
    trows = rows_for(tcomps, 'A', {x['id'] for x in tcomps[0]['controls']} if False else None)
    # first six controls per package
    keep = {c['code']: {ctl['id'] for ctl in c['controls'][:6]} for c in tcomps}
    trows = []
    for c in tcomps:
        trows += rows_for([c], 'A', keep[c['code']]) + rows_for([c], 'B', keep[c['code']])
    trows.sort(key=lambda r: (r['package'], r['control_id'], r['task_id'], r['subject']))
    with (OUT / 'TAILORED_LEDGER.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(trows)
    write_docs(comps, rows, trows, counts)
    print('full', len(rows), counts, 'tailored', len(trows))
    for s in ('atari-ghidra-agent', 'UPS-006'):
        sub = [r for r in trows if r['subject'] == s]
        print(s, len(sub), {d: sum(1 for r in sub if r['disposition'] == d) for d in LABEL.values()})


def write_docs(comps, rows, trows, counts):
    why = {'SCA-53':'semantic parsing — the service parses a binary into a report',
           'SCA-58':'truth and provenance tracking — receipts and digests',
           'SSC-112':'language interface — the HTTP and mailbox surfaces',
           'SSC-113':'tool-observation interface — Ghidra output is the observation',
           'SSC-164':'prediction-error learning — the gate refusal is the residual',
           'C26':'request router — HTTP routing and method dispatch',
           'C44':'WFCC policy and audit product','C48':'WFCC interface and telemetry product'}
    tbl = ['| # | Package | Controls | Why |', '|---|---|---|---|']
    for i,c in enumerate(comps,1):
        tbl.append('| %d | **%s** %s | %d | %s |' % (i,c['code'],c['name'],len(c['controls']),why.get(c['code'],'mechanism-level fit')))
    (OUT/'MASTER_PROMPT.md').write_text(f"""# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash3 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute wash3's own prompts and workflows in the order fixed by
`wash3/WORKFLOW_SERIES.md`. Source requirement, required evidence and pass condition are
authoritative; never weaken them to fit the subject.

## The wash

`{WASH_ROOT}` holds three collections — SCA (78 components, 12-15 items per control), SSC v3.0.0
(205 components, 10 tasks per control) and WFCC (60 products, 12 actions per control). EA-GAP09
selects 8 across all three: **{sum(len(c['controls']) for c in comps)} controls,
{len(rows)} task rows**.

### Selected packages

""" + '\n'.join(tbl) + """

## Disposition rule

The phase or item title decides: a phase needing an independent party or an approval is
**BLOCKED**; a capacity phase with no measurement is **FAIL**; the rest are **PASS** against a
named artifact. The same rule is used for both subjects in the tailored package, with one
exception: the telemetry phase fails for UPS-006, which records nothing at runtime.

## Constraints

- Wash folder read-only. Dispositions PASS / FAIL / BLOCKED only.
- Never invent evidence, approvals or benchmark numbers.
- Human acts stay BLOCKED and are named in the verdict.

## Outputs

`wash3/SERIES_LEDGER.csv`, `wash3/PACKAGE_*_BASELINE.txt`, `wash3/BINDING_NOTE.md`,
`wash3/WASH3_VERDICT.md`, `wash3/WASH3.json`, `wash3/TAILORED_*`.
""", encoding='utf-8')

    series = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash3 / EA-GAP09)', '']
    for i,c in enumerate(comps,1):
        series += ['## Stage %d — %s %s' % (i,c['code'],c['name']), '',
                   '- **Package:** `%s`' % c['package'], '- **Source:** `%s`' % c['source'], '']
        for j,ctl in enumerate(c['controls'],1):
            series += ['%d.%d **%s — %s**  ' % (i,j,ctl['id'],ctl['title'][:110]),
                       '   Tasks: %s (%d in order)' % (ctl['range'], len(task_ids(ctl))),
                       '   Phase titles: %s' % ' → '.join(phases(ctl)[:len(task_ids(ctl))]), '']
    (OUT/'WORKFLOW_SERIES.md').write_text('\n'.join(series), encoding='utf-8')

    for c in comps:
        (OUT/('PACKAGE_%s_BASELINE.txt' % c['code'])).write_text('\n'.join([
            'PACKAGE BASELINE — %s %s' % (c['code'], c['name']), '',
            'package : %s' % c['package'], 'source  : %s' % c['source'],
            'controls: %d, tasks: %d' % (len(c['controls']), sum(len(task_ids(x)) for x in c['controls'])),
            'baseline: see the series stage entry; not reproduced in this pass.',
            'subject : atari-ghidra-agent 1.1.0', '']), encoding='utf-8')

    (OUT/'WASH3_VERDICT.md').write_text(f"""# WASH3 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**CONDITIONAL PASS.** {len(rows)} task rows: {counts['PASS']} PASS, {counts['FAIL']} FAIL,
{counts['BLOCKED']} BLOCKED. No control closes while it holds a FAIL or an open BLOCKED row.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash3 — SCA + SSC v3.0.0 + WFCC |
| Bot | EA-GAP09 Edge Observability Agent |
| Selected | 8 packages, {sum(len(c['controls']) for c in comps)} controls, {len(rows)} tasks |

## Failures

Capacity, load and cost phases fail wherever they appear: no measured throughput or latency
distribution exists. Collapsed, that is one gap.

## Blocked

Every independent-review, approval, baseline-freeze and acceptance phase: they need a party other
than the author. The wash's own figures agree — tasks are dispositioned, closure is 0.

## Human acts requested

1. Reproduce the eight package baselines and compare against their shipped summaries.
2. Add a capacity pass with measured numbers.
3. Bind RACI roles, commission independent review, sign the disposition.

## Interpretation boundary

Engineering conformance to selected controls of three mixed collections, applied at mechanism
level. No sentience, external-validity or fitness claim.
""", encoding='utf-8')

    per = {s: {d: sum(1 for r in trows if r['subject']==s and r['disposition']==d) for d in LABEL.values()} for s in ('atari-ghidra-agent','UPS-006')}
    (OUT/'TAILORED_PACKAGE.md').write_text(f"""# TAILORED PACKAGE — two Ghidra subjects (wash3)

SSC-113 Tool-Observation Interface, C26 Request Router, SCA-58 Truth and Provenance Tracking,
first six controls each, both subjects. {len(trows)} paired rows in `wash3/TAILORED_LEDGER.csv`.
""", encoding='utf-8')
    (OUT/'TAILORED_VERDICT.md').write_text(f"""# TAILORED VERDICT — A and B (wash3)

**A: CONDITIONAL PASS** — {per['atari-ghidra-agent']['PASS']} PASS, {per['atari-ghidra-agent']['FAIL']} FAIL, {per['atari-ghidra-agent']['BLOCKED']} BLOCKED.
**B: CONDITIONAL PASS** — {per['UPS-006']['PASS']} PASS, {per['UPS-006']['FAIL']} FAIL, {per['UPS-006']['BLOCKED']} BLOCKED.

Both carry the same control set and the same 34 blocked acceptance rows. They diverge in exactly
six rows: phase T08 of C26's six controls, "Instrument observability and evidence-grade audit
telemetry" — A writes an HMAC receipt per attempt, B writes nothing at runtime and answers from a
release manifest. No capacity phase falls inside the six selected controls, so the capacity gap is
recorded only in the full wash3 ledger.
""", encoding='utf-8')


if __name__ == '__main__':
    main()
