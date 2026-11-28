#!/usr/bin/env python3
"""Offline harness: evaluate CHECKLIST.json against the files on disk.

Version 1.5 keeps the thirty-four checks honest without leaving the disk: it
reads, parses and hashes files and compares them with what the repository
declares. It opens no connections. The catalogue and wash checks read the records written under this root.
The live sandbox is a separate program
(sandbox.py), and the evidence it leaves behind (build/LIVE.json) is read here
as a file, never re-fetched.
"""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TUPLE = ['principal', 'environment', 'observations', 'actions', 'authority', 'objective',
         'constraints', 'policy', 'memory', 'update_regime', 'oversight', 'stopping_rule',
         'evaluation_protocol']
KNOWN = ['E%d' % i for i in range(1, 23)]
FORBIDDEN = ['url' + 'lib', 'req' + 'uests', 'sock' + 'et', 'url' + 'open', 'aio' + 'ht' + 'tp']
DESIGN = re.compile(r'^[A-Z]-[A-Z][0-9]{2}$')
PROGRAMME = re.compile(r'^D[0-9]{5}$')
HEX64 = re.compile(r'^[0-9a-f]{64}$')


def read(p):
    return (ROOT / p).read_text(encoding='utf-8', errors='replace')


def blob(p):
    return (ROOT / p).read_bytes()


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load(path):
    try:
        return json.loads(read(path))
    except Exception as exc:
        return {'__error__': str(exc)}


def octl_rows(text):
    rows = []
    for line in text.splitlines():
        if not line or line.startswith('@') or line.startswith('#'):
            continue
        cells = line.split(chr(0x2502))
        if len(cells) == 8:
            rows.append(cells)
    return rows


def check(item):
    kind = item['check']
    value = item['value']
    path = ROOT / item['evidence']
    if kind == 'markdown_min':
        return path.exists() and path.stat().st_size >= value, '%d bytes' % (path.stat().st_size if path.exists() else 0)
    if kind == 'contains_all':
        if not path.exists():
            return False, 'missing'
        text = read(item['evidence'])
        missing = [s for s in value if s not in text]
        return not missing, 'missing: ' + ', '.join(missing[:3]) if missing else 'all present'
    if kind == 'contains':
        return path.exists() and value in read(item['evidence']), 'substring present' if path.exists() else 'missing'
    if kind == 'bytes_min':
        return path.exists() and path.stat().st_size >= value, '%d bytes' % (path.stat().st_size if path.exists() else 0)
    if kind == 'json_keys':
        d = load(item['evidence'])
        missing = [k for k in TUPLE if k not in d]
        return not missing, 'missing: ' + ', '.join(missing) if missing else 'thirteen entries'
    if kind == 'json_mission':
        d = load(item['evidence'])
        ok = len((d.get('objective') or '').strip()) >= 20
        return ok, 'objective declared' if ok else 'objective too short'
    if kind == 'mirror_count':
        manifest = json.loads(read('MANIFEST.json'))
        want = int(manifest['source']['files'])
        want_b = int(manifest['source']['bytes'])
        files = [p for p in (ROOT / 'source').rglob('*') if p.is_file()]
        have = len(files)
        have_b = sum(p.stat().st_size for p in files)
        ok = want == have and want_b == have_b and have > 0
        return ok, 'manifest %d files / %d bytes, disk %d / %d' % (want, want_b, have, have_b)
    if kind == 'workflow_phases':
        d = load(item['evidence'])
        n = len(d.get('phases', []))
        return n >= value, '%d phases' % n
    if kind == 'no_network':
        text = read(item['evidence'])
        hits = [w for w in FORBIDDEN if w in text]
        return not hits, 'clean' if not hits else 'found: ' + ', '.join(hits)
    if kind == 'primary_known':
        d = load(item['evidence'])
        pid = d['equations']['primary']
        return pid in KNOWN, pid
    if kind == 'sums':
        if not path.exists():
            return False, 'missing'
        bad = []
        n = 0
        for line in read(item['evidence']).splitlines():
            line = line.strip()
            if not line:
                continue
            digest, _, rel = line.partition('  ')
            target = ROOT / rel
            if not target.exists():
                bad.append(rel + ' (absent)')
                continue
            if sha(target) != digest:
                bad.append(rel + ' (changed)')
            n += 1
        return not bad, '%d files' % n if not bad else 'bad: ' + ', '.join(bad[:3])
    if kind == 'obx_magic':
        if not path.exists():
            return False, 'missing'
        head = blob(item['evidence'])[:4]
        return head == b'OBX1', 'OBX1 image' if head == b'OBX1' else 'not an OBX1 image'
    if kind == 'receipt_ok':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        ok = (d.get('status') == 'OK' and bool(d.get('output', {}).get('delivered'))
              and int(d.get('inputs', {}).get('in', {}).get('bytes', 0)) > 0)
        return ok, 'status %s, output delivered' % d.get('status')
    if kind == 'seal_pinned':
        d = load('build/receipt.json')
        if not path.exists():
            return False, 'missing'
        seal = ''
        for line in read(item['evidence']).splitlines():
            if line.startswith('@seal sha512:'):
                seal = line.split(None, 1)[1]
                break
        return bool(seal) and seal == d.get('source_seal'), 'seal matches the receipt' if seal else 'no seal line'
    if kind == 'live_ok':
        if not path.exists():
            return False, 'missing'
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        health = d.get('health') or {}
        ok = (health.get('status') == 'live'
              and str(d.get('url', '')).startswith('http://127.0.0.1:')
              and (d.get('run') or {}).get('status') == 'OK'
              and (d.get('refused') or {}).get('status') == 'REFUSED')
        return ok, 'live on %s, run OK, refusal refused' % d.get('url') if ok else 'evidence incomplete'
    if kind == 'loopback_only':
        if not path.exists():
            return False, 'missing'
        text = read(item['evidence'])
        ok = '127.0.0.1' in text and '0.0.0.0' not in text
        return ok, 'binds loopback only' if ok else 'not loopback-only'
    if kind == 'component_ok':
        if not path.exists():
            return False, 'missing'
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        cat = d.get('catalogue') or {}
        design = d.get('design') or {}
        progs = d.get('programmes') or []
        problems = []
        if d.get('schema') != 'FUTURE.COMPONENT/1.0':
            problems.append('schema')
        if str(cat.get('version')) != '1.0.0':
            problems.append('catalogue version')
        if not HEX64.match(str(cat.get('release_sha256', ''))):
            problems.append('release digest')
        if not DESIGN.match(str(design.get('id', ''))):
            problems.append('design id')
        if len(str(design.get('name', ''))) < 8:
            problems.append('design name')
        if not HEX64.match(str(design.get('description_sha256', ''))):
            problems.append('description digest')
        if progs and (len(progs) > 3 or not all(PROGRAMME.match(str(p.get('id', ''))) for p in progs)):
            problems.append('programmes')
        if not progs:
            problems.append('no programme')
        if len(str(d.get('boundary', ''))) < 40:
            problems.append('boundary')
        return not problems, ('design %s, %d programme(s)' % (design.get('id'), len(progs))) if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'audit_ok':
        if not path.exists():
            return False, 'missing'
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        s = d.get('summary') or {}
        errors = [f for f in d.get('findings', []) if f.get('severity') == 'error']
        ok = (d.get('status') == 'clean' and not errors
              and int(s.get('files', 0)) >= 12 and int(s.get('octl_rows', 0)) >= 6)
        return ok, '%d files, %d lines, %d findings' % (s.get('files', 0), s.get('lines', 0), len(d.get('findings', []))) if ok else 'audit not clean'
    if kind == 'version_ok':
        man = load('MANIFEST.json')
        spec = load('AGENTSPEC.json')
        want = str(value)
        ok = (str(man.get('version')) == want and str(spec.get('version')) == want
              and want in read('README.md') and ('VERSION = %s' % repr(want)) in read('sandbox.py'))
        return ok, 'version %s' % want if ok else 'version not %s everywhere' % want
    if kind == 'sandbox_hardened':
        if not path.exists():
            return False, 'missing'
        text = read(item['evidence'])
        need = ['MAX_HEADER', 'MAX_CONCURRENCY', 'MAX_OUTPUT', 'MAX_CONNECTIONS', 'MAX_PATH',
                'no-store', '431', '405', '411', '400', '/version', '/source',
                'REQUEST_TIMEOUT', 'RUN_TIMEOUT']
        missing = [t for t in need if t not in text]
        bad = [t for t in ('0.0.0.0', 'SimpleHTTPRequestHandler') if t in text]
        return not missing and not bad, ('boundaries present' if not missing else 'missing: ' + ', '.join(missing)) if not bad else 'forbidden: ' + ', '.join(bad)
    if kind == 'unit_rows':
        if not path.exists():
            return False, 'missing'
        text = read(item['evidence'])
        rows = octl_rows(text)
        ids = [r[0] for r in rows]
        seal = any(l.startswith('@seal sha512:') for l in text.splitlines())
        ok = len(rows) >= 6 and len(set(ids)) == len(ids) and seal
        return ok, '%d rows, seal present' % len(rows) if ok else '%d rows, unique %d, seal %s' % (len(rows), len(set(ids)), seal)
    if kind == 'changelog_current':
        if not path.exists():
            return False, 'missing'
        ver = str(load('MANIFEST.json').get('version', ''))
        hit = re.search(r'^## [0-9]{4}-[0-9]{2}-[0-9]{2} - ' + re.escape(ver) + r'$',
                        read(item['evidence']), re.M)
        return bool(hit and ver), ('entry for %s' % ver) if hit else ('no dated entry for %s' % ver)

    if kind == 'catalog_ok':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        comp = load('COMPONENT.json')
        problems = []
        if d.get('schema') != 'FUTURE.CATALOG/1.0':
            problems.append('schema')
        did = str((comp.get('design') or {}).get('id', ''))
        if str((d.get('design') or {}).get('id', '')) != did:
            problems.append('design mismatch')
        scan = d.get('scan') or {}
        for k, v in (('designs', 145), ('programmes', 500), ('evidence', 702),
                     ('handoffs', 20), ('routes', 10), ('language_profiles', 8),
                     ('language_sources', 29), ('examples', 6), ('schemas', 2)):
            if int(scan.get(k, -1)) != v:
                problems.append('scan ' + k)
        sel = d.get('selection') or {}
        for k in ('programmes', 'evidence', 'handoffs', 'routes'):
            if len(d.get(k) or []) != int(sel.get(k, -1)):
                problems.append('selection ' + k)
        ev = d.get('evidence') or []
        if not ev or not all(r.get('design_id') == did for r in ev):
            problems.append('evidence rows')
        progs = d.get('programmes') or []
        if not progs or not all(PROGRAMME.match(str(p.get('programme_id', ''))) for p in progs):
            problems.append('programmes')
        files = d.get('files') or []
        if len(files) < 20 or not all(HEX64.match(str(f.get('sha256', ''))) for f in files):
            problems.append('catalogue files')
        if len(str(d.get('boundary', ''))) < 80:
            problems.append('boundary')
        note = '%d programmes, %d evidence rows, %d files hashed' % (len(progs), len(ev), len(files))
        return not problems, note if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'catalog_scan':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        scan = d.get('scan') or {}
        rows = scan.get('csv') or {}
        want = {'DESIGNS.csv': 145, 'PROGRAMMES.csv': 500, 'EVIDENCE_MAP.csv': 702,
                'HANDOFF_RECORDS.csv': 20, 'INTEGRATION_ROUTES.csv': 10}
        bad = [k for k, v in want.items() if int(rows.get(k, -1)) != v]
        files = d.get('files') or []
        ok = (not bad and scan.get('csv_agree') is True
              and int(scan.get('catalogue_files', 0)) == len(files)
              and int(scan.get('manifest_matched', 0)) >= 20)
        note = '%d files, %d manifest lines matched' % (scan.get('catalogue_files'), scan.get('manifest_matched'))
        return ok, note if ok else 'csv or manifest disagreement: ' + ', '.join(bad)
    if kind == 'graph_ok':
        if not path.exists():
            return False, 'missing'
        try:
            root = ElementTree.fromstring(path.read_bytes())
        except Exception as exc:
            return False, 'parse: %s' % exc
        text = ''.join(root.itertext())
        d = load('CATALOG.json')
        ids = [str((d.get('design') or {}).get('id', ''))]
        ids += [str(p.get('programme_id', '')) for p in (d.get('programmes') or [])]
        missing = [i for i in ids if i and i not in text]
        n = len(list(root.iter('{http://www.w3.org/2000/svg}g')))
        note = '%d groups, %d ids drawn' % (n, len(ids))
        return (not missing and n >= 4), note if not missing else 'missing: ' + ', '.join(missing[:3])
    if kind == 'resources_ok':
        if not path.exists():
            return False, 'missing'
        t = read(item['evidence'])
        d = load('CATALOG.json')
        need = [str((d.get('design') or {}).get('id', ''))]
        need += [str(p.get('programme_id', '')) for p in (d.get('programmes') or [])]
        need += ['CATALOG.json', 'COMPONENT_GRAPH.svg', '702', '145']
        missing = [x for x in need if x and x not in t]
        return not missing, 'sections present' if not missing else 'missing: ' + ', '.join(missing[:3])

    if kind == 'wash_ok':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        man = load('MANIFEST.json')
        rows = d.get('worklist') or []
        problems = []
        if d.get('schema') != 'FUTURE.WASH/1.0':
            problems.append('schema')
        if d.get('agent') != (man.get('id') or man.get('agent')):
            problems.append('agent mismatch')
        if len(rows) < 12:
            problems.append('worklist short')
        ids = [str(r.get('occurrence_id', '')) for r in rows]
        if len(set(ids)) != len(ids) or any(not i for i in ids):
            problems.append('occurrence ids')
        for r in rows:
            st = str(r.get('work_status', ''))
            if st not in ('PLANNED', 'BLOCKED', 'NOT_STARTED'):
                problems.append('status ' + st)
                break
            if r.get('source_disposition') is not None:
                problems.append('disposition set')
                break
            if 'PASS' in st.upper():
                problems.append('pass status')
                break
            if len(str(r.get('gate', ''))) < 10 or len(str(r.get('required_evidence', ''))) < 10:
                problems.append('gate or evidence')
                break
        return not problems, '%d records, all planned' % len(rows) if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'wash_registry':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        fams = (d.get('registry') or {}).get('families') or []
        sel = (d.get('selection') or {}).get('components') or []
        rows = d.get('worklist') or []
        problems = []
        if len(fams) != 3:
            problems.append('families')
        tc = tk = tt = 0
        for f in fams:
            fid = str(f.get('family_id', 'family'))
            if int(f.get('files', 0)) <= 0 or int(f.get('bytes', 0)) <= 0:
                problems.append(fid + ' size')
            if not HEX64.match(str(f.get('digest', ''))):
                problems.append(fid + ' digest')
            tc += int(f.get('components', 0))
            tk += int(f.get('controls', 0))
            tt += int(f.get('tasks', 0))
            mine = {c.get('component_id') for c in sel if c.get('family') == f.get('family_id').replace('wash_', '')}
            if not set(f.get('selected') or []).issubset(mine):
                problems.append(fid + ' selection')
        if not HEX64.match(str((d.get('monograph') or {}).get('sha256', ''))):
            problems.append('monograph hash')
        if not HEX64.match(str((d.get('plan') or {}).get('sha256', ''))):
            problems.append('plan hash')
        if int((d.get('monograph') or {}).get('pages', 0)) != 81 or int((d.get('plan') or {}).get('pages', 0)) != 34:
            problems.append('page counts')
        co = d.get('coverage') or {}
        ctl = [r for r in rows if int(r.get('task_count', 0)) > 0]
        if int(co.get('components_total', 0)) != tc or int(co.get('controls_total', 0)) != tk or int(co.get('tasks_total', 0)) != tt:
            problems.append('corpus totals')
        if int(co.get('components_selected', 0)) != len(sel):
            problems.append('components selected')
        if int(co.get('controls_selected', 0)) != len(ctl):
            problems.append('controls selected')
        if int(co.get('tasks_selected', -1)) != sum(int(r.get('task_count', 0)) for r in ctl):
            problems.append('tasks selected')
        note = '%d components, %d controls, %d tasks in the registry' % (tc, tk, tt)
        return not problems, note if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'wash_cites':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        anchors = (d.get('monograph') or {}).get('anchors') or []
        problems = []
        if len(anchors) < 6:
            problems.append('anchors short')
        for a in anchors:
            sec = str(a.get('section', ''))
            if not re.match(r'^[0-9]+(\.[0-9]+)?$', sec):
                problems.append('section ' + sec)
                break
            pp = int(a.get('printed_page', 0))
            pdf = int(a.get('pdf_page', 0))
            if not (1 <= pp <= 81 and 14 <= pdf <= 81):
                problems.append('page ' + sec)
                break
            if len(str(a.get('title', ''))) < 10 or len(str(a.get('use', ''))) < 10:
                problems.append('anchor text ' + sec)
                break
        inv = (d.get('plan') or {}).get('invariants') or []
        if len(inv) < 5:
            problems.append('invariants short')
        rep = d.get('report') or {}
        if not rep or int((rep.get('counts') or {}).get('blocked', -1)) != len(d.get('worklist') or []):
            problems.append('final report counts')
        for r in d.get('worklist') or []:
            if len(str(r.get('review_requirement', ''))) < 10 or len(str(r.get('blocker', ''))) < 10:
                problems.append('review or blocker')
                break
        return not problems, '%d anchors, %d invariants' % (len(anchors), len(inv)) if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'wash_docs':
        if not path.exists():
            return False, 'missing'
        d = load('WASH.json')
        text = read(item['evidence'])
        sel = (d.get('selection') or {}).get('components') or []
        need = [str(d.get('agent', '')), 'KerJEPA', 'Wash Consolidation Processing Plan', 'Coverage']
        need += [str(c.get('component_id', '')) for c in sel]
        missing = [x for x in need if x and x not in text]
        readme = read('README.md')
        if 'WASH.json' not in readme:
            missing.append('README link')
        return not missing, 'readable record and README link' if not missing else 'missing: ' + ', '.join(missing[:3])

    if kind == 'source_index':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        man = load('MANIFEST.json')
        rows = sorted((f for f in (man.get('files') or [])
                       if str(f.get('path', '')).startswith('source/')),
                      key=lambda f: f['path'])
        h = hashlib.sha256()
        total = 0
        for f in rows:
            h.update((f['path'] + '\t' + f['sha256'] + '\n').encode('utf-8'))
            total += int(f['bytes'])
        files = [p for p in (ROOT / 'source').rglob('*') if p.is_file()]
        disk_bytes = sum(p.stat().st_size for p in files)
        m = d.get('mirror') or {}
        problems = []
        if d.get('schema') != 'FUTURE.SOURCE_INDEX/1.0':
            problems.append('schema')
        if int(m.get('files', -1)) != len(rows) or int(m.get('files', -2)) != len(files):
            problems.append('file count')
        if int(m.get('bytes', -1)) != total or int(m.get('bytes', -2)) != disk_bytes:
            problems.append('bytes')
        if h.hexdigest() != d.get('corpus_digest'):
            problems.append('corpus digest')
        if int((d.get('manifest') or {}).get('source_entries', -1)) != len(rows):
            problems.append('manifest entries')
        if sum(int(e.get('files', 0)) for e in (d.get('extensions') or [])) != len(rows):
            problems.append('extension totals')
        if sum(int(t.get('files', 0)) for t in (d.get('top_level') or [])) != len(rows):
            problems.append('top-level totals')
        note = '%d files, %d bytes, digest %.16s' % (len(rows), total, h.hexdigest())
        return not problems, note if not problems else 'problems: ' + ', '.join(problems)
    if kind == 'source_probe':
        d = load(item['evidence'])
        if '__error__' in d:
            return False, 'unreadable: ' + d['__error__']
        man = load('MANIFEST.json')
        src = d.get('source') or {}
        hit = d.get('lookup') or {}
        row = next((f for f in (man.get('files') or []) if f.get('path') == hit.get('path')), None)
        problems = []
        if src.get('status') != 200 or int(src.get('files', 0)) < 1:
            problems.append('source status')
        if hit.get('status') != 200 or row is None or hit.get('sha256') != row.get('sha256'):
            problems.append('lookup')
        if hit.get('content_served') is not False:
            problems.append('content served')
        if (d.get('miss') or {}).get('status') != 404:
            problems.append('miss')
        if (d.get('traversal') or {}).get('status') != 400:
            problems.append('traversal')
        if (d.get('chunked') or {}).get('status') != 411:
            problems.append('chunked')
        note = 'source 200, lookup 200, miss 404, traversal 400, chunked 411'
        return not problems, note if not problems else 'problems: ' + ', '.join(problems)
    return False, 'unknown check %s' % kind


def main():
    items = json.loads(read('CHECKLIST.json'))['items']
    rows = []
    failures = 0
    for item in items:
        try:
            ok, note = check(item)
        except Exception as exc:
            ok, note = False, 'error: %s' % exc
        if not ok:
            failures += 1
        rows.append((item['id'], 'PASS' if ok else 'FAIL', item['requirement'], note))
    width = max(len(r[2]) for r in rows)
    print('checklist for %s' % ROOT.name)
    print('-' * (width + 22))
    for cid, state, req, note in rows:
        print('%s  %-4s  %-*s  %s' % (cid, state, width, req, note))
    print('-' * (width + 22))
    print('%d checks, %d failed' % (len(rows), failures))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
