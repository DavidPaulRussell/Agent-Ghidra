#!/usr/bin/env python3
"""Offline integrity harness for the Atari / OCTL Ghidra bridge.

Reads CHECKLIST.json, checks every item against files on disk and exits non-zero if any
check fails. It opens no sockets and needs only the Python standard library, so it can be
run before the service starts or on a copy that has never been executed.

    python verify.py            evaluate the checklist
    python verify.py --write    regenerate SHA256SUMS.txt, then evaluate
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SUMS = ROOT / 'SHA256SUMS.txt'
VERSION = '1.2.0'
OBX_TAG = b'OCTL-OBX/1.0\x00'
IGNORE_DIRS = {'__pycache__', 'state'}
IGNORE_SUFFIX = {'.pyc'}
IGNORE_NAMES = {'SHA256SUMS.txt'}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def package_files():
    out = []
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        if p.suffix in IGNORE_SUFFIX or p.name in IGNORE_NAMES or p.name.endswith('.tmp'):
            continue
        out.append(rel)
    return out


def parse_obx1(data: bytes) -> dict:
    """Validate the OCTL image: header, seven contiguous sections, SHA-512 trailer, unit seal."""
    assert data[:4] == b'OBX1', 'magic is not OBX1'
    if int.from_bytes(data[4:6], 'little') != 1:
        raise AssertionError('OBX1 version is not 1')
    sections = int.from_bytes(data[6:8], 'little')
    if sections != 7:
        raise AssertionError('OBX1 section count is not 7')
    if int.from_bytes(data[8:12], 'little') != len(data):
        raise AssertionError('OBX1 length field does not match the file')
    if int.from_bytes(data[12:16], 'little') != 0:
        raise AssertionError('OBX1 reserved field is not zero')
    body, trailer = data[:-64], data[-64:]
    if hashlib.sha512(OBX_TAG + body).digest() != trailer:
        raise AssertionError('OBX1 trailer does not match its body')
    pos, unit_seal = 16, None
    for index in range(sections):
        if data[pos] != index + 1:
            raise AssertionError('OBX1 section %d is out of order' % (index + 1))
        length = int.from_bytes(data[pos + 4:pos + 8], 'little')
        payload = data[pos + 8:pos + 8 + length]
        if index == 0:
            # UNIT: budget u64, out_max u64, caps u8, flags u8, reserved u16, then 64 seal bytes.
            unit_seal = payload[20:84]
        pos += 8 + length
    if pos != len(data) - 64:
        raise AssertionError('OBX1 sections do not end at the trailer')
    return {'bytes': len(data), 'source_seal': unit_seal}


def parse_atari_obx(data: bytes) -> dict:
    """Validate the Atari DOS binary-load container without executing it."""
    if data[:2] != b'\xff\xff':
        raise AssertionError('Atari image does not start with the FFFF marker')
    pos, segments, vectors = 2, [], {}
    while pos < len(data):
        if data[pos:pos + 2] == b'\xff\xff':
            pos += 2
            continue
        if pos + 4 > len(data):
            raise AssertionError('truncated segment header at %d' % pos)
        start = int.from_bytes(data[pos:pos + 2], 'little')
        end = int.from_bytes(data[pos + 2:pos + 4], 'little')
        if end < start:
            raise AssertionError('segment wraps in the shipped image: %04X-%04X' % (start, end))
        length = end - start + 1
        if pos + 4 + length > len(data):
            raise AssertionError('segment %04X-%04X runs past end of file' % (start, end))
        chunk = data[pos + 4:pos + 4 + length]
        segments.append((start, end, length))
        for address, value in ((0x02E0, chunk), (0x02E2, chunk)):
            for offset in range(2):
                at = address + offset
                if start <= at <= end:
                    vectors[at] = chunk[at - start]
        pos += 4 + length
    if pos != len(data):
        raise AssertionError('trailing bytes after the last segment')
    return {'segments': segments, 'vectors': vectors, 'bytes': len(data)}


def read_sums() -> dict:
    rows = {}
    for line in SUMS.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        digest, rel = line.split('  ', 1)
        rows[rel] = digest.strip()
    return rows


def write_sums() -> int:
    lines = ['%s  %s' % (sha256_bytes((ROOT / rel).read_bytes()), rel.as_posix()) for rel in package_files()]
    SUMS.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return len(lines)


# --- checks -----------------------------------------------------------------------------------
def c_file_min(path: Path, value) -> tuple[bool, str]:
    if not path.is_file():
        return False, 'missing'
    size = path.stat().st_size
    return size >= int(value), '%d bytes' % size


def c_contains(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8', errors='replace')
    return value in text, 'substring present' if value in text else 'substring absent'


def c_contains_all(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8', errors='replace')
    missing = [v for v in value if v not in text]
    return not missing, 'all present' if not missing else 'missing: ' + ', '.join(missing)


def c_not_contains(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8', errors='replace')
    found = [v for v in value if v in text]
    return not found, 'absent' if not found else 'still present: ' + ', '.join(found)


def c_regex(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8', errors='replace')
    match = re.search(value, text)
    return bool(match), 'matched' if match else 'no match for ' + value


def c_json_keys(path: Path, value) -> tuple[bool, str]:
    obj = json.loads(path.read_text(encoding='utf-8'))
    return len(obj) == int(value), '%d keys' % len(obj)


def c_checklist_items(path: Path, value) -> tuple[bool, str]:
    obj = json.loads(path.read_text(encoding='utf-8'))
    items = obj.get('items') or []
    ids = [i.get('id') for i in items]
    if len(ids) != len(set(ids)):
        return False, 'duplicate checklist ids'
    return len(items) >= int(value), '%d items' % len(items)


def c_obx1(path: Path, value) -> tuple[bool, str]:
    info = parse_obx1(path.read_bytes())
    return True, '%d bytes, trailer valid' % info['bytes']


def c_octl_seal(path: Path, value) -> tuple[bool, str]:
    image = parse_obx1((ROOT / value).read_bytes())
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('@seal sha512:'):
            source = bytes.fromhex(line.split(':', 1)[1])
            return source == image['source_seal'], 'source seal matches the image' if source == image['source_seal'] else 'seals differ'
    return False, 'no @seal line'


def c_atari(path: Path, value) -> tuple[bool, str]:
    info = parse_atari_obx(path.read_bytes())
    run = info['vectors'].get(0x02E0, 0) | (info['vectors'].get(0x02E1, 0) << 8)
    if run != int(value, 0):
        return False, 'RUNAD is %04X' % run
    starts = [s for s, _, _ in info['segments']]
    if run not in starts:
        return False, 'RUNAD %04X is not a segment start' % run
    return True, '%d segments, RUNAD %04X' % (len(info['segments']), run)


def c_sums(path: Path, value) -> tuple[bool, str]:
    rows = read_sums()
    bad = [rel for rel, digest in rows.items() if not (ROOT / rel).is_file() or sha256_bytes((ROOT / rel).read_bytes()) != digest]
    if bad:
        return False, 'mismatch: ' + ', '.join(sorted(bad)[:3])
    files = {p.as_posix() for p in package_files()}
    extra = sorted(files - set(rows))
    missing = sorted(set(rows) - files)
    if extra or missing:
        return False, 'unlisted: %d, stale: %d' % (len(extra), len(missing))
    return True, '%d files verified' % len(rows)


def c_version(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8')
    match = re.search(r"^VERSION\s*=\s*'([^']+)'", text, re.M)
    if not match:
        return False, 'no VERSION constant'
    changelog = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
    ok = match.group(1) == value and ('## ' + value) in changelog
    return ok, 'host %s, changelog %s' % (match.group(1), 'lists it' if ('## ' + value) in changelog else 'does not list it')


def c_wash_ledger(path: Path, value) -> tuple[bool, str]:
    rows = list(csv.DictReader(path.open(encoding='utf-8')))
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    ids = [r['task_id'] for r in rows]
    if len(set(ids)) != len(ids):
        return False, 'duplicate task ids'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED', 'WAIVED', 'NOT-APPLICABLE'):
            return False, 'bad disposition ' + r['disposition']
        f = ROOT / r['bot_artifact']
        if not f.is_file():
            return False, 'missing artifact ' + r['bot_artifact']
        if r['evidence_sha256'] and sha256_bytes(f.read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash_counts(path: Path, value) -> tuple[bool, str]:
    obj = json.loads(path.read_text(encoding='utf-8'))
    rows = list(csv.DictReader((ROOT / 'wash/SERIES_LEDGER.csv').open(encoding='utf-8')))
    counts = {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0}
    for r in rows:
        counts[r['disposition']] = counts.get(r['disposition'], 0) + 1
    ok = obj['tasks'] == len(rows) and obj['controls'] == 9 and obj['counts'] == counts
    return ok, '%d tasks, %d PASS, %d FAIL, %d BLOCKED' % (len(rows), counts['PASS'], counts['FAIL'], counts['BLOCKED'])


def c_wash_controls(path: Path, value) -> tuple[bool, str]:
    rows = json.loads(path.read_text(encoding='utf-8'))
    comps = {r['component'] for r in rows}
    controls = {r['control'] for r in rows}
    tasks = sum(len(r['tasks']) for r in rows)
    series = (ROOT / 'wash/WORKFLOW_SERIES.md').read_text(encoding='utf-8')
    missing = [r['control'] for r in rows if r['control'] not in series]
    ok = len(comps) == 3 and len(controls) == 9 and tasks == 90 and not missing
    return ok, '%d components, %d controls, %d tasks' % (len(comps), len(controls), tasks)


def c_wash_blocked(path: Path, value) -> tuple[bool, str]:
    verdict = (ROOT / 'wash/WASH_VERDICT.md').read_text(encoding='utf-8')
    rows = list(csv.DictReader((ROOT / 'wash/SERIES_LEDGER.csv').open(encoding='utf-8')))
    blocked = [r['task_id'] for r in rows if r['disposition'] == 'BLOCKED']
    missing = [t for t in blocked if t not in verdict]
    return not missing, 'all %d blocked ids named' % len(blocked)


def _ledger_rows(rel):
    return list(csv.DictReader((ROOT / rel).open(encoding='utf-8')))


def c_wash1_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash1/SERIES_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    keys = [r['task_id'] + r['package'] for r in rows]
    if len(set(keys)) != len(keys):
        return False, 'duplicate rows'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
        f = ROOT / r['bot_artifact']
        if not f.is_file():
            return False, 'missing artifact ' + r['bot_artifact']
        if r['evidence_sha256'] and sha256_bytes(f.read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash1_shape(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    series = (ROOT / 'wash1/WORKFLOW_SERIES.md').read_text(encoding='utf-8')
    missing = [c for c in d['packages'] if c not in series]
    ok = len(d['packages']) == 6 and d['controls'] == 108 and d['tasks'] == 1296 and not missing
    return ok, '%d packages, %d controls, %d tasks' % (len(d['packages']), d['controls'], d['tasks'])


def c_tailored_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash1/TAILORED_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    subjects = {r['subject'] for r in rows}
    if subjects != {'atari-ghidra-agent', 'UPS-006'}:
        return False, 'subjects: %s' % sorted(subjects)
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), set()).add(r['subject'])
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
    odd = [k for k, v in pairs.items() if len(v) != 2]
    if odd:
        return False, '%d unpaired tasks' % len(odd)
    return True, '%d rows, both subjects on every task' % len(rows)


def c_tailored_artifacts(path: Path, value) -> tuple[bool, str]:
    ups = Path(value)
    if not ups.is_dir():
        return False, 'subject B not found at ' + value
    rows = _ledger_rows('wash1/TAILORED_LEDGER.csv')
    bad = []
    for r in rows:
        base = ups if r['subject'] == 'UPS-006' else ROOT
        f = base / r['subject_artifact']
        if not f.is_file():
            bad.append('%s:%s' % (r['subject'], r['subject_artifact']))
        elif r['evidence_sha256'] and sha256_bytes(f.read_bytes()) != r['evidence_sha256']:
            bad.append('drift %s:%s' % (r['subject'], r['task_id']))
    return not bad, 'all artifacts present, hashes match' if not bad else ', '.join(sorted(set(bad))[:3])


def c_wash2_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash2/SERIES_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    keys = [r['task_id'] + r['package'] for r in rows]
    if len(set(keys)) != len(keys):
        return False, 'duplicate rows'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
        if not (ROOT / r['subject_artifact']).is_file():
            return False, 'missing artifact ' + r['subject_artifact']
        if r['evidence_sha256'] and sha256_bytes((ROOT / r['subject_artifact']).read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash2_shape(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    series = (ROOT / 'wash2/WORKFLOW_SERIES.md').read_text(encoding='utf-8')
    missing = [c for c in d['packages'] if c not in series]
    ok = len(d['packages']) == 6 and d['controls'] == 108 and d['tasks'] == 1080 and not missing
    return ok, '%d packages, %d controls, %d tasks' % (len(d['packages']), d['controls'], d['tasks'])


def c_tailored2_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash2/TAILORED_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    odd = [k for k, v in pairs.items() if set(v) != {'atari-ghidra-agent', 'UPS-006'}]
    return not odd, '%d rows, both subjects on every task' % len(rows)


def c_tailored2_diff(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash2/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    diffs = [v for v in pairs.values() if v['atari-ghidra-agent']['disposition'] != v['UPS-006']['disposition']]
    bad = [v for v in diffs if 'telemetry' not in v['UPS-006']['result'].lower()]
    ok = len(diffs) == 3 and not bad
    return ok, '%d differing rows, all telemetry' % len(diffs)


def c_wash3_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash3/SERIES_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    keys = [r['task_id'] + r['package'] for r in rows]
    if len(set(keys)) != len(keys):
        return False, 'duplicate rows'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
        if not (ROOT / r['subject_artifact']).is_file():
            return False, 'missing artifact'
        if r['evidence_sha256'] and sha256_bytes((ROOT / r['subject_artifact']).read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash3_shape(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    ok = len(d['packages']) == 8 and d['controls'] == 141 and d['tasks'] == 1584
    return ok, '%d packages, %d controls, %d tasks' % (len(d['packages']), d['controls'], d['tasks'])


def c_tailored3_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash3/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    odd = [k for k, v in pairs.items() if set(v) != {'atari-ghidra-agent', 'UPS-006'}]
    ok = len(rows) == int(value) and not odd
    return ok, '%d rows, both subjects on every task' % len(rows)


def c_tailored3_diff(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash3/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    diffs = [v for v in pairs.values() if v['atari-ghidra-agent']['disposition'] != v['UPS-006']['disposition']]
    bad = [v for v in diffs if 'telemetry' not in v['UPS-006']['result'].lower()]
    ok = len(diffs) == int(value) and not bad
    return ok, '%d differing rows, all telemetry' % len(diffs)


def c_wash4_record(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    ok = (d.get('status') in ('absent', 'empty') and d.get('packages') == 0
          and d.get('controls') == 0 and d.get('tasks') == 0
          and d.get('counts') == {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0})
    return ok, '%s, %d files, %d tasks' % (d.get('status'), d.get('files', -1), d.get('tasks', -1))


def c_wash4_verdict(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8')
    ok = 'NOT-APPLICABLE' in text and '0 packages, 0 controls and 0 tasks' in text
    return ok, 'zero-row verdict recorded' if ok else 'verdict does not state the zero-row fact'


def c_wash5_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash5/SERIES_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    keys = [r['task_id'] + r['package'] for r in rows]
    if len(set(keys)) != len(keys):
        return False, 'duplicate rows'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
        if not (ROOT / r['subject_artifact']).is_file():
            return False, 'missing artifact'
        if r['evidence_sha256'] and sha256_bytes((ROOT / r['subject_artifact']).read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash5_shape(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    ok = len(d['packages']) == 6 and d['controls'] == 108 and d['tasks'] == 2700
    return ok, '%d packages, %d controls, %d tasks' % (len(d['packages']), d['controls'], d['tasks'])


def c_tailored5_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash5/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    odd = [k for k, v in pairs.items() if set(v) != {'atari-ghidra-agent', 'UPS-006'}]
    ok = len(rows) == int(value) and not odd
    return ok, '%d rows, both subjects on every task' % len(rows)


def c_tailored5_diff(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash5/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    diffs = [v for v in pairs.values() if v['atari-ghidra-agent']['disposition'] != v['UPS-006']['disposition']]
    ok = len(diffs) == int(value)
    return ok, '%d differing rows' % len(diffs)


def c_wash6_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash6/SERIES_LEDGER.csv')
    if len(rows) != int(value):
        return False, '%d rows' % len(rows)
    keys = [r['task_id'] + r['package'] for r in rows]
    if len(set(keys)) != len(keys):
        return False, 'duplicate rows'
    for r in rows:
        if r['disposition'] not in ('PASS', 'FAIL', 'BLOCKED'):
            return False, 'bad disposition'
        if not (ROOT / r['subject_artifact']).is_file():
            return False, 'missing artifact'
        if r['evidence_sha256'] and sha256_bytes((ROOT / r['subject_artifact']).read_bytes()) != r['evidence_sha256']:
            return False, 'hash drift on ' + r['task_id']
    return True, '%d rows, hashes match' % len(rows)


def c_wash6_shape(path: Path, value) -> tuple[bool, str]:
    d = json.loads(path.read_text(encoding='utf-8'))
    ok = len(d['packages']) == 6 and d['controls'] == 108 and d['tasks'] == 1080
    return ok, '%d packages, %d controls, %d tasks' % (len(d['packages']), d['controls'], d['tasks'])


def c_tailored6_ledger(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash6/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    odd = [k for k, v in pairs.items() if set(v) != {'atari-ghidra-agent', 'UPS-006'}]
    ok = len(rows) == int(value) and not odd
    return ok, '%d rows, both subjects on every task' % len(rows)


def c_tailored6_diff(path: Path, value) -> tuple[bool, str]:
    rows = _ledger_rows('wash6/TAILORED_LEDGER.csv')
    pairs = {}
    for r in rows:
        pairs.setdefault((r['package'], r['task_id']), {})[r['subject']] = r
    diffs = [v for v in pairs.values() if v['atari-ghidra-agent']['disposition'] != v['UPS-006']['disposition']]
    bad = [v for v in diffs if 'observability' not in v['UPS-006']['result'].lower() and 'telemetry' not in v['UPS-006']['result'].lower()]
    ok = len(diffs) == int(value) and not bad
    return ok, '%d differing rows, all observability' % len(diffs)


def c_audit_record(path: Path, value) -> tuple[bool, str]:
    text = path.read_text(encoding='utf-8')
    need = value if isinstance(value, list) else [value]
    missing = [n for n in need if n not in text]
    return not missing, 'A and B findings recorded' if not missing else 'missing: ' + ', '.join(missing)


def c_tests_present(path: Path, value) -> tuple[bool, str]:
    missing = [rel for rel in value if not (ROOT / rel).is_file()]
    return not missing, 'all present' if not missing else 'missing: ' + ', '.join(missing)


CHECKS = {
    'file_min': c_file_min, 'contains': c_contains, 'contains_all': c_contains_all,
    'not_contains': c_not_contains, 'regex': c_regex, 'json_keys': c_json_keys,
    'checklist_items': c_checklist_items, 'obx1': c_obx1, 'octl_seal': c_octl_seal,
    'atari': c_atari, 'sums': c_sums, 'version': c_version, 'tests_present': c_tests_present,
    'wash_ledger': c_wash_ledger, 'wash_counts': c_wash_counts, 'wash_controls': c_wash_controls,
    'wash_blocked': c_wash_blocked, 'wash1_ledger': c_wash1_ledger,
    'wash1_shape': c_wash1_shape, 'tailored_ledger': c_tailored_ledger,
    'tailored_artifacts': c_tailored_artifacts, 'wash2_ledger': c_wash2_ledger,
    'wash2_shape': c_wash2_shape, 'tailored2_ledger': c_tailored2_ledger,
    'tailored2_diff': c_tailored2_diff, 'wash3_ledger': c_wash3_ledger,
    'wash3_shape': c_wash3_shape, 'tailored3_ledger': c_tailored3_ledger,
    'tailored3_diff': c_tailored3_diff, 'wash4_record': c_wash4_record,
    'wash4_verdict': c_wash4_verdict, 'wash5_ledger': c_wash5_ledger,
    'wash5_shape': c_wash5_shape, 'tailored5_ledger': c_tailored5_ledger,
    'tailored5_diff': c_tailored5_diff, 'wash6_ledger': c_wash6_ledger,
    'wash6_shape': c_wash6_shape, 'tailored6_ledger': c_tailored6_ledger,
    'tailored6_diff': c_tailored6_diff, 'audit_record': c_audit_record,
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--write', action='store_true', help='regenerate SHA256SUMS.txt first')
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)

    if args.write:
        count = write_sums()
        print('wrote SHA256SUMS.txt for %d files' % count)

    checklist = json.loads((ROOT / 'CHECKLIST.json').read_text(encoding='utf-8'))
    rows, failures = [], 0
    for item in checklist['items']:
        evidence = ROOT / item['evidence'] if item.get('evidence') else ROOT
        fn = CHECKS.get(item['check'])
        try:
            ok, detail = fn(evidence, item.get('value')) if fn else (False, 'unknown check')
        except Exception as exc:
            ok, detail = False, '%s: %s' % (type(exc).__name__, exc)
        failures += 0 if ok else 1
        rows.append({'id': item['id'], 'ok': ok, 'requirement': item['requirement'], 'detail': detail})

    if args.json:
        print(json.dumps({'repository': checklist.get('repository'), 'version': VERSION,
                          'checks': len(rows), 'failed': failures, 'items': rows}, indent=1))
    else:
        print('checklist for %s %s' % (checklist.get('repository'), VERSION))
        print('-' * 105)
        for row in rows:
            print('%s  %-5s %-78s %s' % (row['id'], 'PASS' if row['ok'] else 'FAIL', row['requirement'][:78], row['detail']))
        print('-' * 105)
        print('%d checks, %d failed' % (len(rows), failures))
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
