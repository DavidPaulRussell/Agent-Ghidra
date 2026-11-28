# Agent-Ghidra

Two packages, each committed as shipped in its release zip, plus a GPL-3.0 `LICENSE`,
`NOTICE` and `COPYRIGHT` in each folder.

| folder | release | what it is |
|---|---|---|
| [`atari-ghidra-agent/`](atari-ghidra-agent/) | 1.2.0 | Atari / OCTL Ghidra bridge: a 6502 Atari client that submits Ghidra analysis jobs through an Atari800 `H:` mailbox to the host service `host.py`, then displays the report |
| [`UPS-006__ghidra/`](UPS-006__ghidra/) | 1.5.1 | UPS-006 - Ghidra: a single-agent repository with a sealed OCTL/1.0 unit, a loopback sandbox, and a curated snapshot of the Ghidra source in `source/` (20,502 files) |

Each package has its own `README.md`, `CHANGELOG.md`, `SHA256SUMS.txt` and offline `verify.py`.

## Line endings

The checksums cover exact bytes. The root `.gitattributes` turns off line-ending conversion
everywhere except `UPS-006__ghidra/source/`, where Ghidra's own `.gitattributes` applies.
On Windows, clone with LF checkout so the snapshot matches its hashes:

    git clone -c core.autocrlf=false -c core.eol=lf https://github.com/DavidPaulRussell/Agent-Ghidra

## License

Both packages are COPYRIGHT (C) 2026 RUSSELL PHILIP SMITHSON and licensed under the
GNU General Public License, version 3 only (GPL-3.0-only). Each folder has its own
`LICENSE` (the GPL-3.0 text), `NOTICE` and `COPYRIGHT`.

The exception is `UPS-006__ghidra/source/`: it is a snapshot of Ghidra and keeps
Ghidra's own `LICENSE` (Apache License 2.0) and `NOTICE`; `source/licenses/` and
`source/GPL/` cover the bundled third-party and GPL components.
