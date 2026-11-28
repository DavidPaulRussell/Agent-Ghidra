"""Execute assembled Atari code with py65 and a host-backed CIO mock."""
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
from py65.devices.mpu6502 import MPU
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'atari'))
import bridge

def load(data):
    assert data[:2] == b'\xff\xff'
    mem = [0]*65536; pos=2
    while pos < len(data):
        if data[pos:pos+2]==b'\xff\xff': pos+=2; continue
        start=int.from_bytes(data[pos:pos+2],'little'); end=int.from_bytes(data[pos+2:pos+4],'little'); pos+=4
        assert end>=start and pos+end-start+1<=len(data)
        mem[start:end+1]=data[pos:pos+end-start+1]; pos+=end-start+1
    return mem

def execute(mailbox, name, service):
    m=load((ROOT/'atari'/'GHIDRA.OBX').read_bytes()); c=MPU(memory=m); c.pc=m[0x2e0]|m[0x2e1]<<8
    c.stPushWord(0x1fff); out=bytearray(); files={}; closed_req=False
    for i in range(3000000):
        if c.pc == 0x2000 and i: return bytes(out), closed_req
        if c.pc != 0xe456: c.step(); continue
        x=c.x; cmd=m[0x342+x]; addr=m[0x344+x]|m[0x345+x]<<8; size=m[0x348+x]|m[0x349+x]<<8
        if cmd==5 and x==0:
            b=name.encode()+b'\x9b'; assert len(b)<=size; m[addr:addr+len(b)]=b; c.y=1
        elif cmd in (3,33):
            s=bytearray(); a=addr
            while m[a]!=0x9b: s.append(m[a]); a+=1
            device=s.decode('ascii'); assert device.startswith('H1:'); path=mailbox/device[3:].lower()
            if cmd==33:
                path.unlink(missing_ok=True); c.y=1
            else:
                mode=m[0x34a+x]
                try: files[x]=path.open('wb' if mode==8 else 'rb'); c.y=1
                except FileNotFoundError: c.y=170
        elif cmd==11:
            data=bytes(m[addr:addr+size])
            if x==0: out.extend(data)
            else: files[x].write(data)
            c.y=1
        elif cmd==12:
            f=files.pop(x, None); c.y=1
            path=Path(f.name) if f else None
            if f: f.close()
            if path and path.name=='agent.req':
                closed_req=True; service()
        elif cmd==7:
            b=files[x].read(size)
            if b: m[addr:addr+len(b)]=b; c.y=1
            else: c.y=136
        else: raise AssertionError('unexpected CIO %s' % cmd)
        c.pc=(c.stPopWord()+1)&0xffff
    raise AssertionError('client did not return')

class TestClient(unittest.TestCase):
    def test_live_mocked_bridge_and_stale_marker(self):
        with tempfile.TemporaryDirectory() as t:
            d=Path(t); (d/'agent.rdy').write_bytes(b'stale'); (d/'agent.rpt').write_bytes(b'STALE')
            def service():
                self.assertFalse((d/'agent.rdy').exists())
                self.assertEqual((d/'agent.req').read_bytes(), b'SAMPLE.EXE\x9b')
                bridge.publish(d, b'LIVE RESULT\x9b')
            output, sent=execute(d, 'SAMPLE.EXE', service)
            self.assertTrue(sent); self.assertIn(b'LIVE RESULT', output); self.assertNotIn(b'STALE',output)
    def test_invalid_empty_input(self):
        with tempfile.TemporaryDirectory() as t:
            output,sent=execute(Path(t),'', lambda: self.fail('unexpected request'))
            self.assertFalse(sent); self.assertIn(b'INVALID INPUT',output)
if __name__=='__main__': unittest.main()
