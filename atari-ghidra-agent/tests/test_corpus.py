"""Validate the shipped Atari binary using the user-supplied OBX corpus toolkit.
Uses the external corpus read-only. Override OBX_CORPUS to point to its root.
"""
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CORPUS = Path(os.environ.get('OBX_CORPUS', r'C:\Users\russe\.deepai-code\scratch\2026-11-28-can-i-get-a-highly-cd65b293\obx-corpus'))
sys.path.insert(0, str(CORPUS/'tools'))
import obx

class CorpusTest(unittest.TestCase):
    def test_all_profiles(self):
        data = (ROOT/'atari'/'GHIDRA.OBX').read_bytes()
        for profile in obx.PROFILES:
            with self.subTest(profile=profile):
                doc = obx.parse(data, profile)
                self.assertEqual(doc.kind, 'obx')
                self.assertTrue(doc.ok(), doc.findings)
                self.assertEqual(doc.vectors(), {'run': 0x2000, 'init': None})
                self.assertEqual([(s.start, s.end) for s in doc.segments], [(0x2000, 0x21b7), (0x2208, 0x228a), (0x02e0, 0x02e1)])
                self.assertEqual(set(doc.codes()), {'S013'})
                self.assertEqual(obx.build([(s.start, s.data) for s in doc.segments]), data)
if __name__ == '__main__': unittest.main()
