# D00.05 — Requirements specification

**KNOWLEDGE.** Functional and non-functional requirements, **approved by the project owner on 2026-12-11**. Ids are stable; the milestone that delivers each requirement is in brackets.

## Functional requirements

| id | requirement | priority | milestone |
|---|---|---|---|
| FR-01 | Register and manage official sources (`registry/sources.csv` → database) | critical | M02 |
| FR-02 | Discover new legal publications (for JORADP, by issue enumeration, OBS-001/002) | critical | M02 |
| FR-03 | Download and preserve original files with their hash (`SC-03`) | critical | M02 |
| FR-04 | Extract Arabic and French text, with OCR when there is no text layer | critical | M03 |
| FR-05 | Identify document, article and paragraph structure, with source page references | critical | M03 |
| FR-06 | Normalise legal references and metadata | critical | M04 |
| FR-07 | Link amendments, repeals and replacements to the affected provisions | high | M04 |
| FR-08 | Maintain historical versions (`LD-02`) | high | M01/M04 |
| FR-09 | Human validation and correction workflow (ADR-002) | critical | M04 |
| FR-10 | Search by reference, domain, document type, date and keyword | critical | M05 |
| FR-11 | Semantic search | high | M05 |
| FR-12 | REST API with OpenAPI documentation | critical | M06 |
| FR-13 | Every result returns its source citation and validation status (`LD-01`, `LD-04`) | critical | M06 |
| FR-14 | Export records for AI applications (machine output kept separate, `LD-03`) | high | M06 |
| FR-15 | Monitor sources for new publications on a schedule | high | M08 |

## Non-functional requirements

| id | requirement | how it is checked |
|---|---|---|
| NFR-01 traceability | every published record has its provenance chain | M07 check: 100% (`LD-01`) |
| NFR-02 fidelity | extracted text preserves the original wording | M03 accuracy test on a hand-validated sample |
| NFR-03 bilingual | AR (RTL, Unicode normalisation, Arabic-Indic and Western digits) and FR (accents, abbreviations) end to end | test fixtures in both languages |
| NFR-04 temporal integrity | no silent overwrite | append-only storage; tests (`LD-02`) |
| NFR-05 security | authentication, authorisation, audit log; TLS verification always on (`SC-02`) | M06 / M08 review |
| NFR-06 reliability | failed pipeline stages are retryable and idempotent | M02 tests |
| NFR-07 extensibility | a new source or domain needs no schema change | M01 model review |
| NFR-08 maintainability | modular, testable components | CI |
| NFR-09 observability | run metrics, logs, error tracking | M08 |
| NFR-10 interoperability | versioned, stable API contracts (`/api/v1`) | M06 |
| NFR-11 lawful collection | per-source permission before automation (`SC-01`) | registry field `collection_permission` |

## Bilingual specifics

- Arabic and French editions are linked manifestations. Either one may be missing (OBS-003, OBS-007).
- Exact search is per language. Cross-language retrieval is a separate, later capability (M05+), and a French query is not assumed to find Arabic text.

## Lifecycles (two independent ones)

- **Technical:** discovered → collected → extracted → normalised → validated → published (→ reprocessed/superseded, never deleted).
- **Legal:** adopted → published → in force → amended / repealed / expired, set only on evidence (`LD-04`).

A record can be technically validated while its legal status is still `unknown`.
