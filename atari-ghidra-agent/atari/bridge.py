#!/usr/bin/env python3
"""Atari800 H1: mailbox bridge to the in-process OCTL-gated Ghidra worker.

Use only in a private local directory; one Atari session / one request at a time.
"""
import argparse
import os
from pathlib import Path
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import host
from export_report import render, atascii

MAX_REQ = 80
VALID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,78}\Z')

def publish(directory, data):
    directory = Path(directory)
    tmp = directory / 'agent.tmp'; report = directory / 'agent.rpt'; ready = directory / 'agent.rdy'
    # Publication protocol: no marker until the whole result is durable and atomically replaced.
    with tmp.open('wb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, report)
    tmp = directory / 'ready.tmp'
    with tmp.open('wb') as f:
        f.write(b'OK\x9b'); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, ready)

def serve_one(directory, inputs, timeout=650):
    directory = Path(directory); req = directory / 'agent.req'
    # A reader can see the file before the Atari closes it; ATASCII EOL commits it.
    try:
        with req.open('rb') as f: raw = f.read(MAX_REQ + 1)
    except (FileNotFoundError, PermissionError): return False
    if not raw.endswith(b'\x9b') and len(raw) <= MAX_REQ: return False
    # Atomic ownership transfer prevents a complete request from being submitted twice.
    claimed = directory / 'claim.tmp'
    try: os.replace(req, claimed)
    except (FileNotFoundError, PermissionError): return False
    try:
        with claimed.open('rb') as f: raw = f.read(MAX_REQ + 1)
        if len(raw) > MAX_REQ or not raw.endswith(b'\x9b'): raise ValueError('INVALID OR TOO LONG REQUEST')
        name = raw[:-1].decode('ascii')
        if not VALID.fullmatch(name) or name in ('.', '..'): raise ValueError('INVALID SAMPLE NAME')
        target = Path(inputs) / name
        job = host.enqueue(str(target))
        jid = job['id']; deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with host.lock: job = host.jobs[jid].copy()
            if job['status'] in ('completed', 'partial', 'failed', 'interrupted'): break
            time.sleep(.25)
        if job['status'] not in ('completed', 'partial'):
            raise ValueError('JOB ' + job['status'].upper() + ': ' + job.get('error','TIMED OUT'))
        p = host.STATE / jid / 'report.json'
        if host.sha_file(p) != job['report_sha256']: raise ValueError('REPORT INTEGRITY FAILED')
        import json
        report = json.loads(p.read_text(encoding='utf-8'))
        header = 'JOB ' + jid[:12] + '\nSTATUS: ' + job['status'] + '\n'
        publish(directory, atascii(header) + render(report))
    except Exception as exc:
        # No stack traces or local paths in the Atari response.
        host.receipt('atari_bridge_failure', None, {'error_type': type(exc).__name__})
        publish(directory, atascii('ANALYSIS FAILED\nCHECK HOST LOG AND INPUT NAME\n'))
    finally:
        claimed.unlink(missing_ok=True)
    return True

def run(directory, inputs):
    directory = Path(directory).resolve(strict=True)
    if not directory.is_dir(): raise ValueError('mailbox must be a directory')
    # Fail closed on stale/in-flight requests after a restart. Operator decides whether to delete them.
    if any((directory/n).exists() for n in ('agent.req','claim.tmp','agent.rdy')):
        raise ValueError('mailbox not empty: remove stale agent.req, claim.tmp and agent.rdy before starting')
    print('Atari H1 mailbox:', directory, flush=True)
    while True:
        try: served = serve_one(directory, inputs)
        except Exception: served = False
        if not served: time.sleep(.2)
