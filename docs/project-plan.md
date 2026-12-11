# Project plan — milestones 00–08

**KNOWLEDGE.** The agreed milestone sequence and the acceptance criterion that gates each one.
Origin: the planning conversation with ChatGPT of 2026-12-11 ("Planifier une base juridique"), as adopted by the project owner. Scope decisions: ADR-002.

A milestone is **passed** only when every acceptance criterion is met with recorded evidence (`PR-05`) and the owner signs it off (`PR-01`).
Status per milestone lives in `docs/milestones/<mNN>/README.md`.

## 1. Milestones

| id | milestone | key deliverables | acceptance criterion | status |
|---|---|---|---|---|
| M00 | Research and scope definition | charter, taxonomy, source registry, document inventory, requirements, reconnaissance report | a defined and prioritised collection of real documents to ingest; see the full checklist in `docs/milestones/m00/README.md` | **accepted 2026-12-11** |
| M01 | Legal data architecture | conceptual model, ERD, data dictionary, PostgreSQL schema, versioning and amendment model, bilingual manifestations | we can represent a law, its articles, its amendments and its historical versions without losing their relationships | **in progress** (`docs/milestones/m01/README.md`) |
| M02 | Source ingestion pipeline | connectors, downloaders, document registry, duplicate detection, original-file storage, scheduled monitoring | a newly discovered legal document is collected and registered automatically | not started |
| M03 | Document processing and extraction | PDF text extraction, OCR, AR/FR processing, article detection, metadata extraction, confidence scores | a document becomes structured records that keep article references and source pages | not started |
| M04 | Legal normalisation and versioning | reference normalisation, classification, amendment and repeal detection, temporal validity, human validation workflow | we can reconstruct which version of an article applied at a given date, when the evidence supports it | not started |
| M05 | Database and search | relational store, full-text search, semantic index, metadata filters | researchers retrieve documents and articles by reference, keyword and semantic query | not started |
| M06 | API | REST endpoints for documents, articles, search, history and amendments; authentication | another application consumes the knowledge base without direct database access | not started |
| M07 | Quality assurance and legal validation | extraction accuracy tests, traceability checks, duplicate and missing checks, amendment consistency, review procedures | every published record has verifiable provenance and a defined validation status | not started |
| M08 | Deployment and maintenance | Docker deployment, ingestion schedules, logging and monitoring, backup, documentation | the platform runs continuously and takes in new material without manual rebuilds | not started |

## 2. Method per milestone

Investigation → architecture → implementation → experimentation on real Algerian documents → documentation.
Each significant choice becomes an ADR (`docs/architecture/decisions/`), and each measurement becomes an OBS entry.

## 3. Quality metrics (targets are set per milestone)

| metric | measures | first target |
|---|---|---|
| source traceability | % of records linked to an original publication | 100% of published records (`LD-01`) |
| extraction accuracy | fidelity of extracted article text | set in M03 |
| metadata completeness | % of documents with required metadata | set in M01 |
| duplicate rate | duplicate documents or articles | set in M02 |
| amendment coverage | % of identified amendments represented | set in M04 |
| search relevance | retrieved provisions answer the query | set in M05 |
| pipeline reliability | % of successful ingestion runs | set in M08 |

## 4. Proposed technical stack (not decided)

The planning conversation proposed a modular monolith: Python, FastAPI, PostgreSQL (FTS + pgvector), MinIO, Prefect, PyMuPDF, Tesseract, Docker Compose, Pytest.
**None of this is decided.** Each choice is made as an ADR in M01/M02, where it is needed.
