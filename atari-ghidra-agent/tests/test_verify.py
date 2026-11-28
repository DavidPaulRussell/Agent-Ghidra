"""The offline harness must pass a clean copy and fail a tampered one."""
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
IGNORE = shutil.ignore_patterns('__pycache__', 'state', '*.pyc', '*.tmp')

def run_verify(folder):
    return subprocess.run([sys.executable, str(folder / 'verify.py')], cwd=str(folder),
                          capture_output=True, text=True, encoding='utf-8', timeout=120)

class VerifyTest(unittest.TestCase):
    def test_clean_then_tampered(self):
        with tempfile.TemporaryDirectory(prefix='atari-verify-') as tmp:
            copy = Path(tmp) / 'pkg'
            shutil.copytree(ROOT, copy, ignore=IGNORE)
            clean = run_verify(copy)
            self.assertEqual(clean.returncode, 0, clean.stdout + clean.stderr)
            self.assertIn('checks', clean.stdout)

            target = copy / 'atari' / 'agent.asm'
            original = target.read_bytes()
            target.write_bytes(original + b'\n; tampered\n')
            self.assertNotEqual(run_verify(copy).returncode, 0)
            target.write_bytes(original)

            image = copy / 'octl' / 'gate.obx1'
            blob = bytearray(image.read_bytes()); blob[-1] ^= 1
            image.write_bytes(bytes(blob))
            self.assertNotEqual(run_verify(copy).returncode, 0)

if __name__ == '__main__':
    unittest.main()
