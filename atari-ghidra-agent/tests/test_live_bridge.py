"""Real Ghidra job initiated by the assembled 6502 client via a mocked Atari800 H: CIO.
Requires py65 and the shared Ghidra/JDK/OCTL installations.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from test_atari import execute

class LiveBridge(unittest.TestCase):
    def test_atari_to_ghidra_and_back(self):
        with tempfile.TemporaryDirectory(prefix='atari-ghidra-') as tmp:
            root=Path(tmp); inputs=root/'inputs'; inputs.mkdir(); mailbox=root/'mailbox'; mailbox.mkdir(); state=root/'state'
            sample=ROOT.parent/'ghidra-local-agent'/'components'/'jdk-25.0.5.1+2'/'bin'/'jabswitch.exe'
            (inputs/'SAMPLE.EXE').write_bytes(sample.read_bytes())
            log=(root/'host.log').open('w+',encoding='utf-8')
            proc=subprocess.Popen([sys.executable,'-u',str(ROOT/'host.py'),'--input-dir',str(inputs),'--state-dir',str(state),'--atari-mailbox',str(mailbox),'--port','18768'],stdout=log,stderr=subprocess.STDOUT)
            try:
                deadline=time.monotonic()+20
                while time.monotonic()<deadline:
                    log.flush(); txt=(root/'host.log').read_text(encoding='utf-8')
                    if 'Atari H1 mailbox:' in txt and 'Listening' in txt: break
                    if proc.poll() is not None: raise AssertionError(txt)
                    time.sleep(.2)
                else: raise AssertionError('host did not start: '+txt)
                def await_result():
                    end=time.monotonic()+600
                    while time.monotonic()<end:
                        if (mailbox/'agent.rdy').exists(): return
                        if proc.poll() is not None: raise AssertionError('host stopped')
                        time.sleep(.5)
                    raise AssertionError('bridge timeout')
                output,sent=execute(mailbox,'SAMPLE.EXE',await_result)
                self.assertTrue(sent); self.assertIn(b'STATUS: COMPLETED',output)
                self.assertIn(b'FUNCTIONS: 227',output); self.assertIn(b'PORTABLE EXECUTABLE',output)
                jobs=[json.loads(p.read_text()) for p in state.glob('*/job.json')]
                self.assertEqual(len(jobs),1); self.assertTrue(jobs[0]['gate_receipt_sha512'])
                print('PASS: Atari 6502 client submitted a live Ghidra job and received output through mailbox')
            finally:
                proc.terminate()
                try: proc.wait(timeout=10)
                except subprocess.TimeoutExpired: proc.kill(); proc.wait()
                log.close()
if __name__=='__main__': unittest.main()
