#!/usr/bin/env python3
"""Render a Ghidra report as bounded ATASCII text.

The mailbox bridge imports render()/atascii() automatically. The CLI remains for
manual inspection or for copying a report to a disk image as D1:GHIDRA.RPT.
"""
import argparse
import json
from pathlib import Path
import textwrap


def atascii(text):
    return text.upper().encode('ascii', errors='replace').replace(b'\n', b'\x9b')

def render(report):
    p = report['program']
    lines = ['GHIDRA STATIC REPORT', 'NOT EXECUTED - VERIFY FINDINGS',
             'NAME: ' + p['name'], 'FORMAT: ' + p['format'],
             'LANG: ' + p['language'], 'BASE: ' + p['image_base'],
             'FUNCTIONS: ' + str(report['function_count']),
             'TIMEOUT: ' + str(p['analysis_timed_out']),
             'FUNCTION LIST (FIRST 40):']
    for f in report['functions']:
        lines.append(f['entry'] + ' ' + f['name'])
    lines.append('TRUNCATED: ' + str(report['functions_truncated']))
    lines.append('SEE HOST FOR DECOMPILATION')
    return atascii('\n'.join(line for item in lines for line in (textwrap.wrap(str(item), 38, replace_whitespace=True) or [''])) + '\n')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('report', type=Path); p.add_argument('destination', type=Path)
    a = p.parse_args(); a.destination.write_bytes(render(json.loads(a.report.read_text(encoding='utf-8'))))
    print('Wrote', a.destination, '- transfer as D1:GHIDRA.RPT')
if __name__ == '__main__': main()
