# Open work

**KNOWLEDGE.** What is owed. Every ledger entry with status `open` or `blocked`
appears here (the audit checks it); an entry leaves when an observation
**resolves** it.

## Open items

| item | owed because | next step |
|---|---|---|
| Owner acceptance of M00 | `docs/milestones/m00/README.md` | owner accepts, then M01 starts |
| Check whether DGI, BoA and MJ PDFs and older Gazette years have a text layer | `docs/milestones/m00/reconnaissance-report.md` | one sample per source; DGI is now permitted (ADR-004) |
| Inspect Customs (P2) and Ministry of Commerce (P2) | `docs/milestones/m00/reconnaissance-report.md` | browser inspection (Customs needs a pinned intermediate, OBS-005) |
| Model documents that exist in only one language | OBS-003 | Milestone 01 data model |
| OCR for the scanned Gazette issues of 1975–1996 (6 files, 299 pages) | OBS-018 | M03 OCR engine ADR; M01 provenance of OCR'd text |
| Arabic text normalisation (presentation forms, bidi, digits, reversed numbers) and an unusable-text-layer fallback | OBS-020 | M01 raw versus normalised text; M03 implementation |
| Design article segmentation that handles quoted code articles, and versioning for partial amendments ("sans changement") | OBS-013 | M01 versioning model; M03 segmentation |
| Review the terms of use of AAPI and the Ministry of Commerce (DGI and JORADP done: OBS-014) | OBS-011 | read each site's legal notice and record what it says |

## Unroutable task categories

Tasks that matched no row of `CLAUDE.md` §5 — each is a missing routing row.

| task | date | resolved by |
|---|---|---|
