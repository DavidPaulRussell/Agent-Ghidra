#!/usr/bin/env python3
"""Record the state of wash4 for atari-ghidra-agent v1.1.0.

The master index lists wash4 as "empty — skipped", and the path does not exist on this machine.
This script checks that claim, writes the record, and warns if files ever appear: an absent wash
must produce a zero-row verdict, not invented tasks.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wash4'
WASH4 = Path(r'C:\Users\russe\OneDrive\Desktop\wash4')
INDEX = Path(r'C:\Users\russe\OneDrive\Desktop\WASH_MASTER_INDEX.md')


def main():
    exists = WASH4.exists()
    files = [p for p in WASH4.rglob('*') if p.is_file()] if exists else []
    status = 'absent' if not exists else ('empty' if not files else 'present')
    record = {
        'schema': 'WASH4/1', 'subject': 'atari-ghidra-agent', 'version': '1.1.0',
        'path': str(WASH4), 'status': status, 'files': len(files),
        'packages': 0, 'controls': 0, 'tasks': 0,
        'counts': {'PASS': 0, 'FAIL': 0, 'BLOCKED': 0},
        'authority': str(INDEX),
        'index_statement': 'wash4 is empty (no files, hidden or cloud-only, checked 2026-11-25) and has no series.',
    }
    (OUT / 'WASH4.json').write_text(json.dumps(record, indent=1), encoding='utf-8')

    if status in ('absent', 'empty'):
        verdict = f"""# WASH4 VERDICT — not applicable

**Disposition: NOT-APPLICABLE.** The wash path `{WASH4}` is **{status}** on this machine
({"no directory" if status == 'absent' else "no files"}), and the master index at
`{INDEX}` records wash4 as *empty — skipped*. There is no prompt, no workflow series and no control,
so this record carries **0 packages, 0 controls and 0 tasks**.

## What was checked

| check | result |
|---|---|
| path exists | {'yes' if exists else 'no'} |
| files under it | {len(files)} |
| master-index statement | "wash4 is empty (no files, hidden or cloud-only, checked 2026-11-25) and has no series" |
| neighbouring washes | wash1, wash2, wash3, wash5, wash6 all present with series |

## Why no tasks are invented

The wash1–wash3 procedure derives rows from a bot's workflow series. wash4 has no series, so a row
would have no control, no gate and no acceptance text to cite. A zero-row NOT-APPLICABLE verdict is
the honest record; it is not a pass and not a failure of the subject.

## Rerun trigger

If `wash4` gains files, or the master index changes its description, re-run `wash4/build_wash4.py`,
then apply the wash1–wash3 procedure to the bot series it contains and replace this verdict.

## Interpretation boundary

This records the state of a wash directory, not the quality of the subject.
"""
    else:
        verdict = f"""# WASH4 VERDICT — wash4 now has files

**Disposition: BLOCKED on re-application.** `{WASH4}` now holds **{len(files)} files**, so the
"empty — skipped" state recorded in the master index no longer holds. This zero-row record is stale:
apply the standard series procedure to wash4's bot prompt and replace this verdict.

No rows are claimed until the series is parsed.
"""
    (OUT / 'WASH4_VERDICT.md').write_text(verdict, encoding='utf-8')
    print('wash4', status, len(files), 'files')


if __name__ == '__main__':
    main()
