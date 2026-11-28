#!/usr/bin/env python3
"""UPS-006 - call the headless sandbox of this agent over loopback.

The client speaks to a running sandbox, never to a network:

    python sandbox.py --port 18385 &
    python sandbox_client.py http://127.0.0.1:18385 --health
    python sandbox_client.py http://127.0.0.1:18385 --source
    python sandbox_client.py http://127.0.0.1:18385 --file README.md
    python sandbox_client.py http://127.0.0.1:18385 --charter build/charter.txt
    python sandbox_client.py http://127.0.0.1:18385 --text "permit=0"

With no flags it posts this repository's own charter to /run and prints the receipt.
"""
import json
import sys
from http.client import HTTPConnection
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
AGENT = 'UPS-006'


def call(url, method='GET', body=None):
    parts = urlsplit(url)
    conn = HTTPConnection(parts.hostname or '127.0.0.1', parts.port or 80, timeout=180)
    try:
        conn.request(method, parts.path or '/', body=body,
                     headers={'Content-Type': 'text/plain; charset=utf-8'} if body is not None else {})
        resp = conn.getresponse()
        payload = resp.read()
        try:
            return resp.status, json.loads(payload)
        except Exception:
            return resp.status, payload.decode('utf-8', 'replace')
    finally:
        conn.close()


def main(argv):
    if not argv:
        url = 'http://127.0.0.1:18385'
    else:
        url = argv[0]
        argv = argv[1:]
    if '--health' in argv:
        return call(url + '/health')
    if '--version' in argv:
        return call(url + '/version')
    if '--seal' in argv:
        return call(url + '/seal')
    if '--source' in argv:
        return call(url + '/source')
    if '--file' in argv:
        i = argv.index('--file')
        if i + 1 >= len(argv):
            return 400, {'status': 'REFUSED', 'reason': '--file needs a mirrored path'}
        rel = argv[i + 1].lstrip('/')
        return call(url + '/source/' + rel)
    body = None
    known = {'--health', '--version', '--seal', '--source', '--file', '--text', '--charter'}
    unknown = [a for a in argv if a.startswith('--') and a not in known]
    if unknown:
        return 400, {'status': 'REFUSED', 'reason': 'unknown flag %s' % unknown[0]}
    if '--text' in argv:
        i = argv.index('--text')
        if i + 1 >= len(argv):
            return 400, {'status': 'REFUSED', 'reason': '--text needs a body'}
        body = argv[i + 1].encode('utf-8')
    elif '--charter' in argv:
        i = argv.index('--charter')
        if i + 1 >= len(argv):
            return 400, {'status': 'REFUSED', 'reason': '--charter needs a path'}
        body = Path(argv[i + 1]).read_bytes()
    else:
        body = (ROOT / 'build' / 'charter.txt').read_bytes()
    return call(url + '/run', 'POST', body)


if __name__ == '__main__':
    status, payload = main(sys.argv[1:])
    print(json.dumps({'http': status, 'agent': AGENT, 'response': payload}, indent=1))
