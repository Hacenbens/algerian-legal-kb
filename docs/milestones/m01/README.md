# Milestone 01 — Legal data architecture

**KNOWLEDGE.** Entry point for M01. Plan: `docs/project-plan.md`. Opened on 2026-12-11, after M00 was accepted.

**Acceptance criterion (project plan):** we can represent a law, its articles, its amendments and its historical versions without losing their relationships.
Deliverables: conceptual model, ERD, data dictionary, initial PostgreSQL schema. Each modelling choice with viable alternatives becomes an ADR.

## Investigations

The structure was suggested in the external review of the M00 ledger (ChatGPT, 2026-12-11) and is grounded here in recorded evidence.

| id | question | evidence it must satisfy |
|---|---|---|
| I-01 | **Document identity**: how is a legal text identified independently of its PDFs, language editions and consolidated copies? | OBS-007 (consolidated codes), OBS-015 (MJ copies and Gazette originals), `LD-05` |
| I-02 | **Hierarchy**: documents, articles, paragraphs, tables, and **quoted provisions** that belong to another text | OBS-013 (quoted code articles inside Law 25-17) |
| I-03 | **Temporal model**: enactment, publication, entry into force, amendment, repeal | OBS-012 (14 Dec vs 31 Dec), `LD-04` |
| I-04 | **Amendment operations**: insertion, replacement, partial modification ("sans changement jusqu'à"), repeal, renumbering | OBS-013 (351 partial-amendment markers), OBS-015 (a chain of 5 amendments) |
| I-05 | **Bilingual manifestations**: Arabic and French editions linked, never required to both exist | OBS-003, OBS-007, OBS-020 |
| I-06 | **Provenance and validation**: the chain from original file to extraction run, raw text, normalised text, OCR output, human correction and API record | `LD-01`, `LD-03`, OBS-016 (discovery status vs publication status), OBS-017, OBS-018, OBS-020 |

## Test datasets (collected, `registry/collected-files.csv`)

| dataset | documents | files | what it tests |
|---|---|---|---|
| **A — Finance Law 2026** | Law 25-17 (INV-0002) in JORA 2025/088 (INV-0001) | FILE-0001 (FR), FILE-0002 (AR) | segmentation with quoted articles, partial amendments to several codes, separate dates, AR/FR pairing, Arabic normalisation |
| **B — Code de commerce** | Ord. 75-59 (INV-0011), amended by 93-08, 96-27, 05-02, 15-20, 22-09 (INV-0018 – INV-0022) | FILE-0003 – FILE-0014 | amendment chain over 47 years, scanned base text (OBS-018), unusable Arabic text layer in 2005 (OBS-020) |

Known limits of dataset B: whether MJ's list of 5 amendments is complete is not established (OBS-015). The 1975, 1993 and 1996 texts need OCR before their content can be checked (OBS-018).

## Status

| investigation | status |
|---|---|
| I-01 document identity | **done**: [i01-document-identity.md](i01-document-identity.md); ADR-006 proposed, awaiting the owner |
| I-02 – I-06 | not started |
