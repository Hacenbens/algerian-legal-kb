# D00.04 — Legal document inventory

**KNOWLEDGE.** Explains `registry/document-inventory.csv` (operative): **22 real, identifiable documents**: 17 at P0, 4 at P1, 1 at P2.

## Verification column

| value | meaning | count |
|---|---|---|
| `content-verified` | the collected original was read and its identity confirmed | 2 (INV-0001, INV-0002, OBS-012) |
| `url-verified` | the source URL was observed to exist on 2026-12-11; the document content has **not** been read | 14 |
| `listed-by-source` | reference and Gazette issue as listed by an official compilation (MJ); URL not probed | 5 (INV-0018..0022, OBS-015) |
| `unverified-claim` | reference taken from the planning conversation; not yet checked against the source | 0 |
| `to-identify` | known document; its reference or Gazette issue is still to be located | 1 (LF 2025) |

Collected files and their hashes are listed in `registry/collected-files.csv` (`SC-03`).

## Why this pilot set

It mixes the structures the pipeline must handle: a large annual Finance Law, consolidated codes, single laws, bank regulations with amendment chains (2011-07 amends 08-01), the Code de commerce with 5 amending texts over 1993–2022 (OBS-015), a Gazette issue as a container, and both languages, including Arabic-only editions (OBS-007).

## Field notes

- `publication_date` and `effective_date` are separate (`LD-04`). Neither is filled from assumption.
- Primary legislation found only on an institutional site (BoA, AAPI) is flagged so that its Gazette edition is located; the institutional copy is secondary.
