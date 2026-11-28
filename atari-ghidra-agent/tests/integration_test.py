"""Real end-to-end integration test; requires bundled Ghidra and JDK."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]

class ModelStub(BaseHTTPRequestHandler):
    def do_POST(self):
        obj = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        assert self.path == '/api/chat' and obj['model'] == 'test-model'
        result = json.dumps({'message': {'content': 'The test model received evidence.'}}).encode()
        self.send_response(200); self.send_header('Content-Length', str(len(result))); self.end_headers(); self.wfile.write(result)
    def log_message(self, *args): pass

def raw(port, payload, timeout=10):
    import socket as s
    with s.create_connection(('127.0.0.1', port), timeout=timeout) as c:
        c.sendall(payload)
        data = b''
        while b'\r\n\r\n' not in data:
            chunk = c.recv(4096)
            if not chunk: break
            data += chunk
    return int(data.split(b' ', 2)[1])

def request(port, token, route, obj=None, origin=False, method=None):
    data = None if obj is None else json.dumps(obj).encode()
    headers = {'Authorization': 'Bearer ' + token}
    if data is not None: headers['Content-Type'] = 'application/json'
    if origin: headers['Origin'] = 'http://evil.example'
    req = urllib.request.Request('http://127.0.0.1:%s%s' % (port, route), data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp: return resp.status, json.load(resp)
    except urllib.error.HTTPError as e: return e.code, json.load(e)

def main():
    with tempfile.TemporaryDirectory(prefix='ghidra-agent-test-') as tmp:
        root = Path(tmp); inputs = root / 'input'; inputs.mkdir(); state = root / 'state'
        sample = ROOT.parent / 'ghidra-local-agent' / 'components' / 'jdk-25.0.5.1+2' / 'bin' / 'jabswitch.exe'
        (inputs / 'sample.exe').write_bytes(sample.read_bytes())
        port = 18765
        model = ThreadingHTTPServer(('127.0.0.1', 0), ModelStub)
        threading.Thread(target=model.serve_forever, daemon=True).start()
        proc = subprocess.Popen([sys.executable, '-u', str(ROOT/'host.py'), '--input-dir', str(inputs), '--state-dir', str(state), '--port', str(port), '--model', 'test-model', '--model-port', str(model.server_port)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')
        try:
            while True:
                line = proc.stdout.readline()
                if not line: raise AssertionError('service exited before listening')
                if 'Listening' in line: break
            line = proc.stdout.readline(); assert line.startswith('Bearer token'), line
            token = line.strip().split(': ',1)[1]
            assert request(port, token, '/v1/health')[0] == 200
            code, listing = request(port, token, '/v1/jobs?limit=5')
            assert code == 200 and set(listing) == {'count', 'jobs'} and len(listing['jobs']) <= 5
            assert request(port, 'wrong', '/v1/health')[0] == 403
            assert request(port, 'wrong', '/v1/audit')[0] == 403
            assert request(port, token, '/v1/health', origin=True)[0] == 403
            assert request(port, token, '/v1/health', method='PUT')[0] == 405
            big = json.dumps({'path': 'x' * 9000}).encode()
            assert raw(port, b'POST /v1/jobs HTTP/1.1\r\nHost: 127.0.0.1:%d\r\nAuthorization: Bearer %s\r\nContent-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n' % (port, token.encode(), len(big)) + big) == 413
            assert raw(port, b'POST /v1/jobs HTTP/1.1\r\nHost: 127.0.0.1:%d\r\nAuthorization: Bearer %s\r\nContent-Type: application/json\r\nTransfer-Encoding: chunked\r\nConnection: close\r\n\r\n0\r\n\r\n' % (port, token.encode())) == 411
            long_headers = b''.join(b'X-Pad-%d: %s\r\n' % (i, b'p' * 300) for i in range(30))
            assert raw(port, b'GET /v1/health HTTP/1.1\r\nHost: 127.0.0.1:%d\r\nAuthorization: Bearer %s\r\n' % (port, token.encode()) + long_headers + b'Connection: close\r\n\r\n') == 431
            assert request(port, token, '/v1/jobs', {'path': str(sample)})[0] == 400
            refused = [json.loads(s) for s in (state/'audit.jsonl').read_text(encoding='utf-8').splitlines()]
            assert refused[-1]['event'] == 'octl_gate' and refused[-1]['details']['receipt']['status'] == 'REFUSED'
            audit_state = json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:%s/v1/audit' % port, headers={'Authorization': 'Bearer ' + token}), timeout=10).read())
            assert audit_state['count'] > 0 and audit_state['algorithm'] == 'HMAC-SHA256' and len(audit_state['key_fingerprint']) == 64
            code, result = request(port, token, '/v1/jobs', {'path': str(inputs/'sample.exe')}); assert code == 202, result
            jid = result['id']; deadline = time.monotonic()+600
            while time.monotonic() < deadline:
                _, job = request(port, token, '/v1/jobs/'+jid)
                if job['status'] in ('completed','failed','partial'): break
                time.sleep(2)
            print('job:', json.dumps(job), flush=True)
            if job['status'] not in ('completed','partial'):
                for name in ('process.log','ghidra.log'):
                    p=state/jid/name
                    if p.exists(): print(name, p.read_text(encoding='utf-8', errors='replace')[-15000:])
                raise AssertionError('analysis failed or timed out')
            code, report = request(port, token, '/v1/jobs/'+jid+'/report')
            assert code == 200 and report['schema']=='ghidra-agent-report/1'
            assert job['gate_receipt_sha512'] and any(json.loads(s)['event'] == 'octl_gate' and json.loads(s)['details']['receipt']['status'] == 'OK' for s in (state/'audit.jsonl').read_text(encoding='utf-8').splitlines())
            assert report['functions'] and report['function_count'] > 0
            assert report['program']['format'] and report['program']['language']
            assert any(f['decompiled'] for f in report['functions'])
            code, answer = request(port, token, '/v1/jobs/'+jid+'/interpret', {'question': 'What does it do?'})
            assert code == 200 and answer['answer'] == 'The test model received evidence.'
            sys.path.insert(0, str(ROOT)); import host as agent
            audit = state/'audit.jsonl'
            key = b''
            for _ in range(40):
                key = (state/'audit.key').read_bytes()
                if len(key) == 32: break
                time.sleep(0.05)
            assert len(key) == 32, 'audit key length %d' % len(key)
            fresh = json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:%s/v1/audit' % port, headers={'Authorization': 'Bearer ' + token}), timeout=10).read())
            assert agent.verify_audit(audit, key) == fresh['tip'] and fresh['count'] > audit_state['count']
            original = audit.read_bytes(); audit.write_bytes(original.replace(b'submitted', b'submittEd', 1))
            try: agent.verify_audit(audit, key); raise AssertionError('tampered audit accepted')
            except ValueError: pass
            audit.write_bytes(original)
            try: agent.verify_audit(audit, b'\x00' * 32); raise AssertionError('wrong key accepted')
            except ValueError: pass
            report_file = state/jid/'report.json'; saved = report_file.read_bytes(); report_file.write_bytes(saved+b' ')
            assert request(port, token, '/v1/jobs/'+jid+'/report')[0] == 409
            assert request(port, token, '/v1/jobs/'+jid+'/interpret', {'question': 'test'})[0] == 400
            report_file.write_bytes(saved)
            print('PASS: real PE report:', report['program'], 'functions:', report['function_count'])
        finally:
            model.shutdown(); model.server_close()
            proc.terminate()
            try: proc.wait(timeout=10)
            except subprocess.TimeoutExpired: proc.kill(); proc.wait()
if __name__ == '__main__': main()
