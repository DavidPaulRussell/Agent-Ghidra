# Binding note — atari-ghidra-agent v1.1.0 under wash6 / EA-GAP09

Bound bot: **EA-GAP09 Edge Observability Agent**. wash6 is the SSC v3.0.1 release: 205 components,
20,500 controls and 205,000 tasks. EA-GAP09 selects six components covering experience storage,
language interface, tool observation, prediction error, performance feedback and language-prior
leakage.

## Subject contract

| field | value |
|---|---|
| Identity | atari-ghidra-agent 1.1.0 |
| Inputs | HTTP JSON; mailbox `AGENT.REQ`; one sample file |
| Outputs | job records, hashed report, ATASCII mailbox report, `/v1/audit` |
| Owned state | `state/` — per-job directory, `audit.jsonl`, `audit.key` |
| Gates | bearer token, Host/Origin checks, five ceilings, sealed OCTL unit, HMAC chain |

## Records

`wash6/` is the bot's own selection and replaces nothing: the earlier `wash/` pass took three
different components (113/124/141) and nine controls, and remains valid as a narrower record.
`wash6/SERIES_LEDGER.csv` carries 1,080 rows; `wash6/TAILORED_LEDGER.csv` pairs both subjects on
360 rows.

## Finding

The tailored subset diverges in exactly six rows, all *State observability and diagnostics*: A
records each attempt in the HMAC chain, B answers from a release manifest and records nothing at
runtime. No capacity phase falls inside the six selected controls, so the capacity gap is visible
only in the full ledger.

## Human acts outstanding

Owners, independent review, acceptance and release dispositions — named in
`wash6/WASH6_VERDICT.md`.
