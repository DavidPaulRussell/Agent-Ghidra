# Copyright (C) 2026 RUSSELL PHILIP SMITHSON <russellsmithson77@outlook.com>. All rights reserved.
"""Append-only receipt chain (wheel chain, algo=sha256). Verifies offline: no network, no key material."""
import hashlib, json
from pathlib import Path

ALGO = 'sha256'
IDEM_FIELDS = []
GENESIS = "0" * 64


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")


def _h(b: bytes) -> str:
    return hashlib.new(ALGO, b).hexdigest()[:64] if ALGO != "blake2b" else hashlib.blake2b(b, digest_size=32).hexdigest()


def digest(obj) -> str:
    return _h(canonical(obj))


def link(prev: str, body: dict) -> str:
    return _h((prev + digest(body)).encode("utf-8"))


def verify(rows) -> dict:
    errors, prev = [], GENESIS
    for i, row in enumerate(rows):
        body = {k: v for k, v in row.items() if k not in ("hash", "prev_hash")}
        if row.get("prev_hash") != prev:
            errors.append({"index": i, "code": "E_CHAIN_PREV"})
        if row.get("hash") != link(row.get("prev_hash") or GENESIS, body):
            errors.append({"index": i, "code": "E_CHAIN_HASH"})
        prev = row.get("hash") or ""
    return {"ok": not errors, "count": len(rows), "tip": prev if rows else GENESIS, "errors": errors}


class FileChain:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def rows(self):
        return [json.loads(x) for x in self.path.read_text(encoding="utf-8").splitlines() if x.strip()]

    def key(self, body):
        return None if not IDEM_FIELDS or any(f not in body for f in IDEM_FIELDS) else [body[f] for f in IDEM_FIELDS]

    def find(self, body):
        k = self.key(body)
        return next((r for r in self.rows() if k is not None and self.key(r) == k), None)

    def append(self, body: dict) -> dict:
        """Idempotent on IDEM_FIELDS: a second append with the same key returns the first receipt (the double tap is prevented)."""
        prior = self.find(body)
        if prior is not None:
            return dict(prior, duplicate=True)
        rows = self.rows()
        prev = rows[-1]["hash"] if rows else GENESIS
        row = {**body, "prev_hash": prev, "hash": link(prev, dict(body))}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, sort_keys=True, default=str) + "\n")
        return row
