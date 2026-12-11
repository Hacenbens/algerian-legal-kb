# D00.04 — Legal document inventory

**KNOWLEDGE.** Explains `registry/document-inventory.csv` (operative): **17 real, identifiable documents**: 12 at P0, 4 at P1, 1 at P2.

## Verification column

| value | meaning | count |
|---|---|---|
| `url-verified` | the source URL was observed to exist on 2026-12-11; the document content has **not** been read | 14 |
| `unverified-claim` | reference taken from the planning conversation; not yet checked against the source | 1 (Law 25-17) |
| `to-identify` | known document; its reference or Gazette issue is still to be located | 2 (LF 2025, Code de commerce) |

No row is `content-verified` yet. That requires reading the PDFs, which in turn requires the owner's approval to download them (open work).

## Why this pilot set

It mixes the structures the pipeline must handle: a large annual Finance Law, consolidated codes, single laws, bank regulations with amendment chains (2011-07 amends 08-01), a Gazette issue as a container, and both languages, including Arabic-only editions (OBS-007).

## Field notes

- `publication_date` and `effective_date` are separate (`LD-04`). Neither is filled from assumption.
- Primary legislation found only on an institutional site (BoA, AAPI) is flagged so that its Gazette edition is located; the institutional copy is secondary.
