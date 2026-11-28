import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'atari'))
import bridge

class DummyHost:
    def __init__(self): self.receipts=[]; self.calls=[]
    def receipt(self,*args): self.receipts.append(args)
    def enqueue(self,path): self.calls.append(path); raise RuntimeError('expected test rejection')

class BridgeTest(unittest.TestCase):
    def test_partial_wait_and_invalid_paths(self):
        old=bridge.host; fake=DummyHost(); bridge.host=fake
        try:
            with tempfile.TemporaryDirectory() as tmp:
                d=Path(tmp); req=d/'agent.req'; req.write_bytes(b'PARTIAL')
                self.assertFalse(bridge.serve_one(d,d)); self.assertEqual(fake.calls,[])
                req.write_bytes(b'../secret\x9b'); self.assertTrue(bridge.serve_one(d,d))
                self.assertEqual(fake.calls,[]); self.assertTrue((d/'agent.rdy').exists())
                self.assertIn(b'ANALYSIS FAILED',(d/'agent.rpt').read_bytes())
                (d/'agent.rdy').unlink(); req.write_bytes(b'VALID.BIN\x9b')
                self.assertTrue(bridge.serve_one(d,d)); self.assertEqual(len(fake.calls),1)
                (d/'agent.rdy').unlink(); req.write_bytes(b'X'*81)
                self.assertTrue(bridge.serve_one(d,d)); self.assertEqual(len(fake.calls),1)
        finally: bridge.host=old
if __name__=='__main__':unittest.main()
