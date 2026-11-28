"""Check OCTL source/image, all permitted/refused combinations, replay and tampering."""
from itertools import product
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import host

PARAMS = ['in_scope', 'regular', 'size_ok', 'queue_ok', 'permit', 'audit_ok']

class OCTLTests(unittest.TestCase):
    def test_every_boolean_combination(self):
        source = host.GATE_SOURCE.read_bytes(); image = host.GATE_IMAGE.read_bytes()
        built, chk = host.api.build(source, require_seal=True)
        self.assertTrue(chk.ok); self.assertEqual(built, image)
        for bits in product((0, 1), repeat=len(PARAMS)):
            params = dict(zip(PARAMS, bits))
            result, rec = host.octl_gate(params)
            expected = all(bits)
            self.assertEqual(result.status == 'OK', expected, params)
            if expected: self.assertEqual(result.out, b'ALLOW\n')
            else: self.assertEqual(result.status, 'REFUSED')
            self.assertEqual(host.api.core_of(rec), rec['core_sha512'])
            replay, rec2 = host.api.execute(image, {}, params)
            self.assertEqual(rec['core_sha512'], rec2['core_sha512'])
            self.assertEqual(replay.status, result.status)
    def test_every_refusal_has_its_own_code(self):
        codes = {}
        for i, name in enumerate(PARAMS):
            bits = [1] * len(PARAMS); bits[i] = 0
            result, _ = host.octl_gate(dict(zip(PARAMS, bits)))
            self.assertEqual(result.status, 'REFUSED')
            self.assertNotIn(result.exit_code, codes, 'refusal codes must be distinct')
            codes[result.exit_code] = name
    def test_key_creation_is_binary(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(64):
                key = host.load_audit_key(__import__('pathlib').Path(tmp) / ('k%d' % i), create=True)
                self.assertEqual(len(key), 32)
                self.assertEqual(len((__import__('pathlib').Path(tmp) / ('k%d' % i)).read_bytes()), 32)
    def test_audit_cache_matches_full_scan(self):
        import pathlib, tempfile
        saved = (host.STATE if hasattr(host, 'STATE') else None, host.AUDIT_KEY, host.AUDIT_TIP, host.AUDIT_COUNT)
        with tempfile.TemporaryDirectory() as tmp:
            host.STATE = pathlib.Path(tmp); host.AUDIT_KEY = b'' * 32
            host.AUDIT_TIP = host.ZERO; host.AUDIT_COUNT = 0
            for i in range(200):
                host.receipt('probe', None, {'i': i})
            self.assertEqual(host.AUDIT_COUNT, 200)
            tip, count = host.scan_audit(host.STATE / 'audit.jsonl')
            self.assertEqual((tip, count), (host.AUDIT_TIP, 200))
            self.assertEqual(len((host.STATE / 'audit.jsonl').read_text().splitlines()), 200)
        host.STATE, host.AUDIT_KEY, host.AUDIT_TIP, host.AUDIT_COUNT = saved

    def test_tampered_image_rejected(self):
        image = bytearray(host.GATE_IMAGE.read_bytes()); image[-1] ^= 1
        with self.assertRaises(Exception): host.api.execute(bytes(image), {}, {})
if __name__ == '__main__': unittest.main()
