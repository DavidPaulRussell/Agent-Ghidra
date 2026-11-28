# Copyright (C) 2026 RUSSELL PHILIP SMITHSON <russellsmithson77@outlook.com>. All rights reserved.
import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cwagent import chain as C


class ChainBehaviour(unittest.TestCase):
    def setUp(self):
        self.ch = C.FileChain(Path(tempfile.mkdtemp(prefix="cwchain_")) / "r.jsonl")
        for i in range(3):
            self.ch.append({"type": "step", "n": i})

    def test_clean_chain_verifies_offline(self):
        v = C.verify(self.ch.rows())
        self.assertTrue(v["ok"], v)
        self.assertEqual(v["count"], 3)

    def test_tampered_body_fails(self):
        rows = self.ch.rows(); rows[1]["n"] = 99
        self.assertFalse(C.verify(rows)["ok"])

    def test_dropped_row_fails(self):
        rows = self.ch.rows(); del rows[1]
        self.assertFalse(C.verify(rows)["ok"])

    def test_same_input_same_digest(self):
        self.assertEqual(C.digest({"a": 1, "b": [2]}), C.digest({"b": [2], "a": 1}))


if __name__ == "__main__":
    unittest.main()
