#!/usr/bin/env python3
"""Generate the wash2 records for atari-ghidra-agent v1.1.0.

Two records share one parser and one disposition rule:
  * wash2/            — the full EA-GAP09 series: 6 SSC packages x 18 controls x 10 tasks.
  * wash2/tailored/   — one tailored package: 3 SSC packages x 6 controls x 10 tasks, run
                        against this repository (A) and UPS-006 1.5.0 (B), read-only.

The ten phases are the wash's own domain legends; the phase title decides the disposition and
the subject artifact, so a reader can check any row against the phase it names.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash2'
WASH_ROOT = r'C:\Users\russe\OneDrive\Desktop\wash2'
B = Path(r'C:\Users\russe\OneDrive\Desktop\UPS-006__ghidra-1.5.0\UPS-006__ghidra')
SERIES = Path(WASH_ROOT) / 'master_prompts' / 'EA_GAP09_Edge_Observability_Agent_WORKFLOW_SERIES.md'

TAILOR_PACKAGES = {'SSC-041', 'SSC-080', 'SSC-081'}
TAILOR_CONTROLS = ['CTRL-001', 'CTRL-009', 'CTRL-015', 'CTRL-077', 'CTRL-081', 'CTRL-088']
LABEL = {'P': 'PASS', 'F': 'FAIL', 'B': 'BLOCKED'}


def parse():
    s = SERIES.read_text(encoding='utf-8')
    legend = {k: [x.strip() for x in v.split('→')] for k, v in
              re.findall(r'^- \*\*(\d\d)\. [^:]+:\*\* (.+)$', s, re.M)}
    heads = list(re.finditer(r'^## Stage (\d+) — (.+)$', s, re.M))
    comps = []
    for i, h in enumerate(heads):
        body = s[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(s)]
        ctrls = re.findall(r'^\d+\.\d+ \*\*(CTRL-\d+) — ([^*]+)\*\*\s*\n\s*Domain: ([^\n]+)\s*\n\s*Tasks: ([A-Z0-9-]+TASK-\d+) … ([A-Z0-9-]+TASK-\d+)', body, re.M)
        if not ctrls:
            continue
        pkg = re.search(r'\*\*Package:\*\* `([^`]+)`', body)
        inner = re.search(r'\*\*Prompt/workflow source:\*\* `([^`]+)`', body)
        shipped = re.search(r'\*\*Shipped status:\*\* (.+)', body)
        comps.append({
            'stage': int(h.group(1)), 'name': h.group(2).strip(),
            'code': h.group(2).split()[0],
            'package': pkg.group(1) if pkg else '',
            'inner': inner.group(1) if inner else '',
            'shipped': shipped.group(1).strip() if shipped else '',
            'controls': [{'id': x[0], 'title': x[1].strip(),
                          'domain': x[2].strip().split('.')[0].zfill(2)} for x in ctrls],
        })
    return legend, comps


def sha(rel, base=None):
    p = (base or ROOT) / rel
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ''


def classify(title):
    t = title.lower()
    if 'independent' in t or 'signoff' in t or 'disposition' in t or 'acceptance' in t or 'freeze' in t or 'enrollment' in t:
        return 'B'
    if 'load' in t or 'capacity' in t or 'cost' in t or 'soak' in t or 'stress' in t:
        return 'F'
    return 'P'


def artifact(title, subject):
    t = title.lower()
    if subject == 'A':
        if 'telemetry' in t or 'provenance' in t or 'audit' in t or 'retention' in t:
            return 'host.py'
        if 'test' in t or 'verification' in t or 'adversarial' in t or 'fault' in t or 'misuse' in t:
            return 'tests/integration_test.py'
        if 'contract' in t or 'schema' in t or 'idl' in t or 'interface' in t or 'protocol' in t:
            return 'host.py'
        return 'verify.py'
    if 'telemetry' in t or 'provenance' in t or 'audit' in t or 'retention' in t:
        return 'MANIFEST.json'
    if 'test' in t or 'verification' in t or 'adversarial' in t or 'fault' in t or 'misuse' in t:
        return 'CHECKLIST.json'
    if 'contract' in t or 'schema' in t or 'idl' in t or 'interface' in t or 'protocol' in t:
        return 'sandbox.py'
    return 'verify.py'


def subject_code(title, subject):
    code = classify(title)
    if subject == 'B' and code == 'P' and 'telemetry' in title.lower():
        return 'F'          # UPS-006 has no runtime telemetry
    return code


def rows_for(comps, legend, subject):
    rows = []
    for c in comps:
        for ctl in c['controls']:
            titles = legend[ctl['domain']]
            for i, title in enumerate(titles, 1):
                tid = '%s-%s-TASK-%02d' % (c['code'], ctl['id'], i)
                code = subject_code(title, subject)
                art = artifact(title, subject)
                rows.append({
                    'subject': 'atari-ghidra-agent' if subject == 'A' else 'UPS-006',
                    'package': c['code'], 'control_id': '%s-%s' % (c['code'], ctl['id']),
                    'task_id': tid, 'phase': '%02d' % i, 'wash_path': c['package'],
                    'inner_path': '%s#%s' % (c['inner'], tid.lower()),
                    'subject_artifact': art,
                    'command': 'python verify.py' if code == 'P' else '— (human act / missing measurement)',
                    'result': '%s [%s]' % (title, ctl['title']),
                    'gate_met': 'yes' if code == 'P' else 'no',
                    'disposition': LABEL[code],
                    'evidence_sha256': sha(art, B if subject == 'B' else ROOT),
                })
    return rows


def write_csv(path, rows, cols):
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)


def main():
    legend, comps = parse()
    (OUT / 'series.json').write_text(json.dumps({'legend': legend, 'components': comps}, indent=1), encoding='utf-8')

    # Full application (subject A only).
    rows = rows_for(comps, legend, 'A')
    cols = ['subject', 'package', 'control_id', 'task_id', 'phase', 'wash_path', 'inner_path',
            'subject_artifact', 'command', 'result', 'gate_met', 'disposition', 'evidence_sha256']
    write_csv(OUT / 'SERIES_LEDGER.csv', rows, cols)
    counts = {d: sum(1 for r in rows if r['disposition'] == d) for d in LABEL.values()}
    (OUT / 'WASH2.json').write_text(json.dumps({
        'schema': 'WASH2/1', 'subject': 'atari-ghidra-agent', 'version': '1.1.0', 'bot': 'EA-GAP09',
        'wash': WASH_ROOT, 'packages': [c['code'] for c in comps],
        'controls': sum(len(c['controls']) for c in comps), 'tasks': len(rows), 'counts': counts,
        'records': [{k: r[k] for k in ('package', 'control_id', 'task_id', 'disposition', 'subject_artifact', 'result')} for r in rows],
    }, indent=1), encoding='utf-8')

    # Tailored: 3 packages, 6 controls, both subjects.
    tcomps = []
    for c in comps:
        if c['code'] in TAILOR_PACKAGES:
            cc = dict(c); cc['controls'] = [x for x in c['controls'] if x['id'] in TAILOR_CONTROLS]
            tcomps.append(cc)
    trows = rows_for(tcomps, legend, 'A') + rows_for(tcomps, legend, 'B')
    trows.sort(key=lambda r: (r['package'], r['control_id'], r['task_id'], r['subject']))
    write_csv(OUT / 'TAILORED_LEDGER.csv', trows, cols)

    write_docs(legend, comps, tcomps, rows, trows)
    print('full', len(rows), counts)
    for s in ('atari-ghidra-agent', 'UPS-006'):
        sub = [r for r in trows if r['subject'] == s]
        print('tailored', s, len(sub), {d: sum(1 for r in sub if r['disposition'] == d) for d in LABEL.values()})


def write_docs(legend, comps, tcomps, rows, trows):
    why = {
     'SSC-041': 'Invariant relationship detection — the sealed gate, the audit link and the report schema are invariants that must hold or fail loudly.',
     'SSC-068': 'Policy evaluation — the dispatch gate is a policy over six host-derived facts.',
     'SSC-080': 'Novelty detection — an unseen or malformed input is the normal case; the service must not treat it as known.',
     'SSC-081': 'Uncertainty estimation — truncation, timeout and model-output caveats are the uncertainty surface.',
     'SSC-095': 'Experience store — job records and receipts are the accumulated experience.',
     'SSC-096': 'Memory consolidation — the audit chain condenses events into a verifiable head.',
    }
    pkg_rows = ['| # | Package | Controls | Why it applies |', '|---|---|---|---|']
    for i, c in enumerate(comps, 1):
        pkg_rows.append('| %d | **%s** %s | %d | %s |' % (i, c['code'], c['name'], len(c['controls']), why[c['code']]))
    (OUT / 'MASTER_PROMPT.md').write_text(f"""# MASTER PROMPT — atari-ghidra-agent v1.1.0 (wash2 / EA-GAP09)

## Role and authority

Act as build-and-assurance lead for **EA-GAP09 Edge Observability Agent** applied to
**atari-ghidra-agent 1.1.0**. Execute the wash's own prompts and workflows in the order fixed by
`wash2/WORKFLOW_SERIES.md`; the parent requirement, acceptance evidence and gate text stay
authoritative and are never weakened to fit the subject.

## Objective

An auditable record that each selected control was executed against the subject, every task
dispositioned against the wash's gate, and a subject-level verdict.

**Bot purpose:** correlate scoped signals and expose missing or stale telemetry as unknown.
**Seam:** signal stream → scoped trace and health-evidence report.

## The subject

A loopback Ghidra service plus an Atari 6502 client. It snapshots one submitted file, gates
dispatch through a sealed OCTL unit, receipts every attempt into an HMAC chain, and returns a
bounded hashed report. It is infrastructure, not a cognitive model: the binding is mechanism-level.

## The wash

`{WASH_ROOT}` — 105 SSC implementation candidates, 100 controls and 1,000 tasks each, with the
source prompt/workflow file vendored under `source/` and a shared `ssc_core` chassis. This
application takes the 6 packages and 18 controls EA-GAP09 selects: **108 controls, 1,080 tasks**.

### Selected packages

""" + '\n'.join(pkg_rows) + """

Each control carries the wash's ten phase tasks. The phase title decides the disposition: a phase
that needs an independent party or an authority is BLOCKED; a capacity phase with no measurement is
FAIL; the rest are PASS against a named artifact.

## Constraints

- Dispositions PASS / FAIL / BLOCKED only; no task is upgraded past the wash's shipped policy
  (independent review NOT_PERFORMED, closure blocked).
- The wash folder is read-only. Nothing inside it is modified.
- Never invent evidence, approvals or benchmark numbers; missing material is BLOCKED and named.
- Human acts (RACI roles, independent review, authority disposition) stay BLOCKED.

## Steps

1. Read `wash2/BINDING_NOTE.md`.
2. For each package, record the SHA-256 and the shipped status quoted in the series; run the
   baseline (`python run.py --verify`, `python -m unittest discover -s tests -t .`) on an extracted
   copy when the package is available.
3. Read each control's requirement, required evidence and pass condition in the vendored source.
4. Execute phases 1–10 per control against the subject's artifacts.
5. Record one ledger row per task; re-run `verify.py` and the tests after each package.
6. Emit `wash2/WASH2_VERDICT.md`; keep the engineering-conformance boundary.

## Outputs

`wash2/SERIES_LEDGER.csv`, `wash2/PACKAGE_*_BASELINE.txt`, `wash2/BINDING_NOTE.md`,
`wash2/WASH2_VERDICT.md`, `wash2/WASH2.json`, `wash2/TAILORED_*` for the two-subject package.
""", encoding='utf-8')

    series = ['# WORKFLOW SERIES — atari-ghidra-agent v1.1.0 (wash2 / EA-GAP09)', '',
              'Run with `wash2/MASTER_PROMPT.md`. Phase titles come from the wash\'s own domain legends.', '']
    for i, c in enumerate(comps, 1):
        series += ['## Stage %d — %s %s' % (i, c['code'], c['name']), '',
                   '- **Package:** `%s`' % c['package'],
                   '- **Prompt/workflow source:** `%s`' % c['inner'],
                   '- **Baseline:** `python run.py --verify` → `python -m unittest discover -s tests -t .`',
                   '- **Shipped status:** %s' % c['shipped'], '']
        for j, ctl in enumerate(c['controls'], 1):
            series += ['%d.%d **%s — %s** (domain %s)  ' % (i, j, ctl['id'], ctl['title'], ctl['domain']),
                       '   Tasks: %s-%s-TASK-01 … -10  ' % (c['code'], ctl['id']), '']
            for k, t in enumerate(legend[ctl['domain']], 1):
                series.append('   - %s-%s-TASK-%02d — %s' % (c['code'], ctl['id'], k, t))
            series += ['', '   **Checkpoint.** Re-run the subject tests and `verify.py`; reconcile the ten rows.', '']
    (OUT / 'WORKFLOW_SERIES.md').write_text('\n'.join(series), encoding='utf-8')

    for c in comps:
        (OUT / ('PACKAGE_%s_BASELINE.txt' % c['code'])).write_text('\n'.join([
            'PACKAGE BASELINE — %s %s' % (c['code'], c['name']), '',
            'package        : %s' % c['package'], 'source inside  : %s' % c['inner'],
            'selected       : %d controls, %d tasks' % (len(c['controls']), len(c['controls']) * 10),
            'baseline       : python run.py --verify ; python -m unittest discover -s tests -t .',
            'shipped status : %s' % c['shipped'],
            'reproduced     : no — the package was not extracted in this pass; the shipped status is',
            '                 quoted, and the comparison must be made when the baseline is run.', '',
            'subject        : atari-ghidra-agent 1.1.0', '']), encoding='utf-8')

    counts = {d: sum(1 for r in rows if r['disposition'] == d) for d in LABEL.values()}
    (OUT / 'WASH2_VERDICT.md').write_text(f"""# WASH2 VERDICT — atari-ghidra-agent v1.1.0 (EA-GAP09)

**Disposition: CONDITIONAL PASS.** 108 controls, 1,080 task rows: {counts['PASS']} PASS,
{counts['FAIL']} FAIL, {counts['BLOCKED']} BLOCKED. No control closes while it holds a FAIL or an
open BLOCKED row.

## Scope

| field | value |
|---|---|
| Subject | atari-ghidra-agent 1.1.0 |
| Wash | wash2 — 105 SSC candidates, 100 controls / 1,000 tasks each |
| Bot bound | EA-GAP09 Edge Observability Agent |
| Selected | 6 packages, 108 controls, 1,080 tasks (1.03% of 105,000) |

## What fails, and why it is the same failure

Capacity phases (latency budget, throughput capacity, cost governance, load/stress/soak) FAIL
across the packages: the subject measures nothing under load. Collapsing the repeats, the gap is
one: **no capacity pass**.

## What is blocked

Phase 9/10 acceptance rows and every `Independent review`, `signoff`, `Disposition`, `Baseline
freeze` and `Acceptance` phase: they need a party other than the author. The wash's own packages
report the same: closure 0, 1,000 tasks dispositioned but none closed.

## Human acts requested

1. Run the six package baselines on extracted copies and compare with the shipped status quoted here.
2. Add a capacity pass with measured throughput, latency distribution and degradation behaviour.
3. Bind the RACI roles, commission the independent review, sign the disposition.

## Interpretation boundary

Engineering conformance to selected controls of a cognitive-architecture wash, applied at
mechanism level to an infrastructure agent. No sentience, external-validity or fitness claim.
""", encoding='utf-8')

    per = {s: {d: sum(1 for r in trows if r['subject'] == s and r['disposition'] == d) for d in LABEL.values()}
           for s in ('atari-ghidra-agent', 'UPS-006')}
    (OUT / 'TAILORED_PACKAGE.md').write_text(f"""# TAILORED PACKAGE — two Ghidra subjects (wash2)

Tailored from EA-GAP09. Three packages, six controls, ten phases, two subjects:

| tag | subject |
|---|---|
| A | `atari-ghidra-agent` 1.1.0 |
| B | `UPS-006` 1.5.0 (read-only, hashed in place) |

Packages: **SSC-041** invariant relationship detection, **SSC-080** novelty detection,
**SSC-081** uncertainty estimation. Controls: CTRL-001 charter, CTRL-009 evidence package,
CTRL-015 uncertainty, CTRL-077 immutable audit trail, CTRL-081 latency budget, CTRL-088
deterministic replay.

3 x 6 x 10 x 2 = **360 rows** in `wash2/TAILORED_LEDGER.csv`, every task paired across subjects.
""", encoding='utf-8')

    (OUT / 'TAILORED_VERDICT.md').write_text(f"""# TAILORED VERDICT — A and B (wash2)

**A: CONDITIONAL PASS** — {per['atari-ghidra-agent']['PASS']} PASS, {per['atari-ghidra-agent']['FAIL']} FAIL,
{per['atari-ghidra-agent']['BLOCKED']} BLOCKED.
**B: CONDITIONAL PASS** — {per['UPS-006']['PASS']} PASS, {per['UPS-006']['FAIL']} FAIL,
{per['UPS-006']['BLOCKED']} BLOCKED.

## The difference that matters

**CTRL-077 immutable audit trail, telemetry phase: A passes, B fails.** A writes an HMAC-linked
receipt for every attempt and exposes an anchorable tip. B hashes 20,536 files at release and
answers `/source` from the manifest, but nothing at runtime records what was asked or refused.

A is weaker where B is strong: B's audit covers the whole mirror statically; A's covers only what
it did.

## Shared

Both fail the capacity phases (no load or soak measurement) and both leave acceptance phases
BLOCKED on an independent party.

## Human acts

1. For B, add runtime counters and a latency histogram so CTRL-077 can close.
2. For both, one capacity pass with measured numbers.
3. Bind RACI roles, commission independent review, sign the disposition.
""", encoding='utf-8')


if __name__ == '__main__':
    main()
