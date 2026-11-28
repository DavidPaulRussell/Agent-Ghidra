#!/usr/bin/env python3
"""UPS-006 - headless loopback sandbox for the sealed OCTL unit in build/agent.octl.

The sandbox binds 127.0.0.1 and nothing else. Version 1.5 carries the hardening the audit
asked for: a request line and header ceiling, a body ceiling, a connection ceiling, a
concurrency ceiling, a socket timeout, a run timeout, an output ceiling, a Host check
against DNS rebinding, a refusal of chunked bodies and absolute-form targets, and a
fixed set of response headers. It serves no directory and no file content: the one path
a caller supplies is answered from the manifest record, never from disk.

    python sandbox.py --port 18385
    GET  /health    the unit, its seal, its version and the address it listens on
    GET  /version   the agent, its component and the sandbox limits
    GET  /seal      the source seal of the sealed OCTL source
    GET  /charter   the default MSSL 0.3 control document
    GET  /source    the whole mirror: counts, bytes, kinds and one corpus digest
    GET  /source/<path>  metadata for one mirrored file; no content is served
    POST /run       run the unit on the posted control document (empty body: the default)

The toolchain is located through OCTL_HOME, then octl_home.txt in this directory.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UNIT = ROOT / 'build' / 'agent.octl'
CHARTER = ROOT / 'build' / 'charter.txt'
INDEX = ROOT / 'build' / 'SOURCE.json'
MANIFEST = ROOT / 'MANIFEST.json'
AGENT = 'UPS-006'
UNIT_ID = 'agent.ups-006'
COMPONENT = 'M-A12'
VERSION = '1.5.1'
DEFAULT_PORT = 18385
MAX_BODY = 65536
MAX_HEADER = 8192
MAX_OUTPUT = 1048576
MAX_PATH = 512
MAX_CONNECTIONS = 32
MAX_CONCURRENCY = 4
REQUEST_TIMEOUT = 10
RUN_TIMEOUT = 60
BEARER = threading.BoundedSemaphore(MAX_CONCURRENCY)
STATS = {'requests': 0, 'refused': 0, 'errors': 0, 'latencies': []}
STATS_LOCK = threading.Lock()


def telemetry():
    with STATS_LOCK:
        lat = sorted(STATS['latencies'])
        def pct(q):
            return lat[min(len(lat) - 1, int(len(lat) * q))] if lat else 0
        return {'requests': STATS['requests'], 'refused': STATS['refused'],
                'errors': STATS['errors'], 'p50_ms': pct(0.5), 'p95_ms': pct(0.95),
                'window': len(lat)}
_RECORDS = {}
_RECORDS_LOCK = threading.Lock()
LOOPBACK = ('127.0.0.1', '::1', '::ffff:127.0.0.1')


def octl_home():
    candidates = [os.environ.get('OCTL_HOME')]
    pin = ROOT / 'octl_home.txt'
    if pin.is_file():
        candidates.append(pin.read_text(encoding='utf-8').strip())
    for cand in candidates:
        if cand and (Path(cand) / 'octl.py').is_file():
            return Path(cand)
    return None


def source_seal():
    if not UNIT.is_file():
        return ''
    for line in UNIT.read_text(encoding='utf-8', errors='replace').splitlines():
        if line.startswith('@seal sha512:'):
            return line.split(None, 1)[1]
    return ''


def source_index():
    if not INDEX.is_file():
        return None
    try:
        return json.loads(INDEX.read_text(encoding='utf-8'))
    except Exception:
        return None


def records():
    with _RECORDS_LOCK:
        if not _RECORDS:
            try:
                man = json.loads(MANIFEST.read_text(encoding='utf-8'))
            except Exception:
                return {}
            for row in man.get('files') or []:
                p = str(row.get('path', ''))
                if p.startswith('source/'):
                    _RECORDS[p] = {'bytes': int(row.get('bytes', 0)),
                                   'sha256': str(row.get('sha256', ''))}
        return _RECORDS


def source_key(raw):
    """The manifest key a /source/<path> request names, or None if it is not shaped like one."""
    from urllib.parse import unquote
    tail = unquote(raw[len('/source/'):])
    if not tail or len(tail) > MAX_PATH or chr(0) in tail or '\\' in tail:
        return None
    parts = [p for p in tail.split('/') if p not in ('', '.')]
    if not parts or any(p == '..' for p in parts):
        return None
    return 'source/' + '/'.join(parts)


class Server(ThreadingHTTPServer):
    """A connection ceiling above the request concurrency ceiling: idle sockets are threads too."""

    daemon_threads = True

    def __init__(self, address, handler):
        ThreadingHTTPServer.__init__(self, address, handler)
        self.slots = threading.BoundedSemaphore(MAX_CONNECTIONS)

    def process_request(self, request, client_address):
        if not self.slots.acquire(blocking=False):
            try:
                request.sendall(b'HTTP/1.1 503 Service Unavailable'
                                b'\r\nContent-Length: 0\r\nConnection: close\r\n\r\n')
            except OSError:
                pass
            self.shutdown_request(request)
            return
        try:
            ThreadingHTTPServer.process_request(self, request, client_address)
        except Exception:
            self.slots.release()
            raise

    def process_request_thread(self, request, client_address):
        try:
            ThreadingHTTPServer.process_request_thread(self, request, client_address)
        finally:
            self.slots.release()


def run_unit(data):
    home = octl_home()
    if home is None:
        return 503, {'agent': AGENT, 'unit': UNIT_ID, 'status': 'UNAVAILABLE',
                     'reason': 'no OCTL toolchain: set OCTL_HOME or write octl_home.txt'}
    with tempfile.TemporaryDirectory() as td:
        inp = Path(td) / 'charter.txt'
        out = Path(td) / 'out.bin'
        rec = Path(td) / 'receipt.json'
        inp.write_bytes(data)
        cmd = [sys.executable, str(home / 'octl.py'), 'run', str(UNIT),
               '--in', str(inp), '--receipt', str(rec), '-o', str(out), '-q']
        try:
            cp = subprocess.run(cmd, capture_output=True, text=True, timeout=RUN_TIMEOUT)
        except subprocess.TimeoutExpired:
            return 504, {'agent': AGENT, 'unit': UNIT_ID, 'status': 'TIMEOUT',
                         'reason': 'the unit did not finish in %d seconds' % RUN_TIMEOUT}
        except Exception as exc:
            return 500, {'agent': AGENT, 'unit': UNIT_ID, 'status': 'ERROR',
                         'reason': type(exc).__name__}
        receipt = None
        if rec.is_file():
            try:
                receipt = json.loads(rec.read_text(encoding='utf-8'))
            except Exception:
                receipt = {'unreadable': True}
        text = out.read_bytes().decode('utf-8', 'replace') if out.is_file() else ''
        if len(text) > MAX_OUTPUT:
            text = text[:MAX_OUTPUT] + chr(10) + '[truncated]'
        return 200, {'agent': AGENT, 'unit': UNIT_ID,
                     'status': (receipt or {}).get('status', 'TRAP' if cp.returncode == 3 else 'UNKNOWN'),
                     'exit': cp.returncode, 'output': text, 'receipt': receipt,
                     'charter_sha256': hashlib.sha256(data).hexdigest()}


class Handler(BaseHTTPRequestHandler):
    server_version = 'octl-sandbox/1.5'
    sys_version = ''
    protocol_version = 'HTTP/1.1'
    timeout = REQUEST_TIMEOUT

    def log_message(self, *args):
        return

    def _local(self):
        return self.client_address[0] in LOOPBACK

    def _host_ok(self):
        host = (self.headers.get('Host') or '').strip().lower()
        if not host:
            return False
        name = host.split(':')[0]
        return name in ('127.0.0.1', 'localhost', '[::1]')

    def _send(self, code, payload, ctype='application/json', allow=None):
        body = json.dumps(payload, indent=1).encode('utf-8') if ctype == 'application/json' else payload
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        if allow: self.send_header('Allow', allow)
        self.end_headers()
        try:
            self.wfile.write(body)
        except OSError:
            pass
        self._record(code)

    def _guard(self):
        if not self._local():
            self._send(403, {'status': 'REFUSED', 'reason': 'loopback callers only'})
            return False
        if not self._host_ok():
            self._send(403, {'status': 'REFUSED', 'reason': 'host must be loopback'})
            return False
        if not BEARER.acquire(timeout=5):
            self._send(503, {'status': 'BUSY', 'reason': 'at most %d calls at once' % MAX_CONCURRENCY})
            return False
        return True

    def _release(self):
        try:
            BEARER.release()
        except ValueError:
            pass

    def handle_one_request(self):
        self._t0 = time.monotonic()
        return super().handle_one_request()

    def _record(self, code):
        ms = int((time.monotonic() - getattr(self, '_t0', time.monotonic())) * 1000)
        with STATS_LOCK:
            STATS['requests'] += 1
            if code >= 400: STATS['refused'] += 1
            if code >= 500: STATS['errors'] += 1
            STATS['latencies'].append(ms)
            del STATS['latencies'][:-1000]
        try:
            sys.stderr.write('TELEM ' + json.dumps({'t': int(time.time()), 'path': self.path.split('?')[0], 'status': code, 'ms': ms}) + chr(10))
            sys.stderr.flush()
        except OSError:
            pass

    def _too_big(self):
        raw = len(getattr(self, 'requestline', ''))
        for name, value in self.headers.items():
            raw += len(name) + len(value) + 4
        return raw > MAX_HEADER

    def do_GET(self):
        if not self._guard():
            return
        try:
            if self._too_big():
                return self._send(431, {'status': 'REFUSED', 'reason': 'headers above 8 KiB'})
            if self.path[:7].lower() == 'http://' or self.path[:8].lower() == 'https://':
                return self._send(400, {'status': 'REFUSED', 'reason': 'absolute-form targets are not served'})
            path = self.path.split('?')[0]
            if path == '/health':
                return self._send(200, {'agent': AGENT, 'unit': UNIT_ID, 'version': VERSION,
                                        'status': 'live', 'seal': source_seal(),
                                        'url': 'http://127.0.0.1:%d' % self.server.server_address[1],
                                        'engine': 'octl-py/1.0.1', 'charter': 'build/charter.txt',
                                        'telemetry': telemetry()})
            if path == '/version':
                return self._send(200, {'agent': AGENT, 'unit': UNIT_ID, 'version': VERSION,
                                        'component': COMPONENT, 'engine': 'octl-py/1.0.1',
                                        'limits': {'body': MAX_BODY, 'header': MAX_HEADER,
                                                   'output': MAX_OUTPUT,
                                                   'connections': MAX_CONNECTIONS,
                                                   'concurrency': MAX_CONCURRENCY,
                                                   'path': MAX_PATH,
                                                   'request_seconds': REQUEST_TIMEOUT,
                                                   'run_seconds': RUN_TIMEOUT},
                                        'methods': ['GET', 'POST'],
                                        'telemetry': telemetry()})
            if path == '/seal':
                return self._send(200, {'agent': AGENT, 'seal': source_seal()})
            if path == '/charter':
                data = CHARTER.read_bytes() if CHARTER.is_file() else b''
                return self._send(200, data, 'text/plain; charset=utf-8')
            if path == '/source':
                idx = source_index()
                if idx is None:
                    return self._send(503, {'status': 'UNAVAILABLE', 'reason': 'build/SOURCE.json is missing'})
                return self._send(200, idx)
            if path.startswith('/source/'):
                key = source_key(path)
                if key is None:
                    return self._send(400, {'status': 'REFUSED', 'reason': 'not a path under source/'})
                row = records().get(key)
                if row is None:
                    return self._send(404, {'status': 'NOT_FOUND', 'path': key})
                return self._send(200, {'agent': AGENT, 'path': key, 'bytes': row['bytes'],
                                        'sha256': row['sha256'], 'recorded': True,
                                        'content_served': False})
            if path == '/':
                return self._send(200, {'agent': AGENT, 'unit': UNIT_ID, 'version': VERSION,
                                        'endpoints': ['GET /health', 'GET /version', 'GET /seal',
                                                       'GET /charter', 'GET /source',
                                                       'GET /source/<path>', 'POST /run']})
            return self._send(404, {'status': 'NOT_FOUND', 'path': path})
        finally:
            self._release()

    def do_POST(self):
        if not self._guard():
            return
        try:
            if self._too_big():
                return self._send(431, {'status': 'REFUSED', 'reason': 'headers above 8 KiB'})
            if self.path[:7].lower() == 'http://' or self.path[:8].lower() == 'https://':
                return self._send(400, {'status': 'REFUSED', 'reason': 'absolute-form targets are not served'})
            if self.path.split('?')[0] != '/run':
                return self._send(404, {'status': 'NOT_FOUND', 'path': self.path})
            if self.headers.get('Transfer-Encoding'):
                return self._send(411, {'status': 'REFUSED', 'reason': 'chunked bodies are not accepted; send a Content-Length'})
            try:
                n = int(self.headers.get('Content-Length') or 0)
            except ValueError:
                return self._send(400, {'status': 'REFUSED', 'reason': 'bad Content-Length'})
            if n < 0:
                return self._send(400, {'status': 'REFUSED', 'reason': 'bad Content-Length'})
            if n > MAX_BODY:
                return self._send(413, {'status': 'REFUSED', 'reason': 'control document above 64 KiB'})
            ctype = (self.headers.get('Content-Type') or '').split(';')[0].strip().lower()
            if ctype not in ('', 'text/plain', 'application/octet-stream', 'application/json'):
                return self._send(415, {'status': 'REFUSED', 'reason': 'content type not accepted'})
            data = self.rfile.read(n) if n else (CHARTER.read_bytes() if CHARTER.is_file() else b'')
            code, payload = run_unit(data)
            return self._send(code, payload)
        except Exception as exc:
            return self._send(500, {'agent': AGENT, 'unit': UNIT_ID, 'status': 'ERROR',
                                    'reason': type(exc).__name__})
        finally:
            self._release()

    def _method_refused(self):
        self._send(405, {'status': 'REFUSED', 'reason': 'only GET and POST are served',
                         'allow': 'GET, POST'}, allow='GET, POST')

    do_PUT = do_DELETE = do_PATCH = do_OPTIONS = do_HEAD = do_TRACE = do_CONNECT = _method_refused


def main(argv):
    port = DEFAULT_PORT
    findex = 0
    while findex < len(argv):
        a = argv[findex]
        if a in ('--port', '--host'):
            if findex + 1 >= len(argv):
                print(a + ' needs a value', file=sys.stderr)
                return 2
            if a == '--port':
                try:
                    port = int(argv[findex + 1])
                except ValueError:
                    print('--port must be an integer', file=sys.stderr)
                    return 2
                if not 1 <= port <= 65535:
                    print('--port must be between 1 and 65535', file=sys.stderr)
                    return 2
            elif argv[findex + 1] != '127.0.0.1':
                print('the sandbox binds 127.0.0.1 only', file=sys.stderr)
                return 2
            findex += 2
            continue
        print('unknown argument: ' + a, file=sys.stderr)
        return 2
    srv = Server(('127.0.0.1', port), Handler)
    print(json.dumps({'listening': 'http://127.0.0.1:%d' % srv.server_address[1],
                      'agent': AGENT, 'unit': UNIT_ID, 'version': VERSION,
                      'seal': source_seal(),
                      'limits': {'connections': MAX_CONNECTIONS,
                                 'concurrency': MAX_CONCURRENCY,
                                 'path': MAX_PATH}}), flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
