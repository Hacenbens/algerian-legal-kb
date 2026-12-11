# Milestone 00 — Research and scope definition

**KNOWLEDGE.** Entry point for M00. Plan: `docs/project-plan.md`. Scope decisions: ADR-002. Pilot order: ADR-003 (proposed).

## Deliverables

| id | deliverable | file(s) | status |
|---|---|---|---|
| D00.01 | Project charter | [charter.md](charter.md) | done |
| D00.02 | Legal domain taxonomy | `registry/taxonomy.yaml` + [taxonomy.md](taxonomy.md) | done (v0.1.0) |
| D00.03 | Institutional source registry | `registry/sources.csv` + [source-registry.md](source-registry.md) | done (10 sources) |
| D00.04 | Legal document inventory | `registry/document-inventory.csv` + [document-inventory.md](document-inventory.md) | done (17 documents) |
| D00.05 | Requirements specification | [requirements.md](requirements.md) | done — needs owner agreement |
| D00.06 | Source reconnaissance report | [reconnaissance-report.md](reconnaissance-report.md) | done, with 3 carried-forward items |

## Acceptance check (2026-12-11)

| # | criterion | verdict | evidence |
|---|---|---|---|
| 1 | every priority domain has a defined classification | **met** | `registry/taxonomy.yaml`: TAX, PUB, COM, BNK, INV with subdomains |
| 2 | each priority domain has at least one institutional source | **met** | `registry/sources.csv`: TAX→DGI/JORADP, PUB→JORADP/DGPP, COM→MJ/CNRC, BNK→BOA, INV→AAPI |
| 3 | primary legislation is distinguished from guidance and consolidated codes | **met** | authority classes in the taxonomy; `LD-05` |
| 4 | the inventory contains real, identifiable documents | **met** | 17 rows, 14 with verified URLs; content not yet read |
| 5 | Arabic and French collection requirements are documented | **met** | requirements.md (NFR-03, bilingual section); OBS-003, OBS-007 |
| 6 | we understand how the main sources expose and update documents | **met for P0, partial for P1/P2** | OBS-001 – OBS-011; text layer not checked |
| 7 | functional and non-functional requirements are agreed | **pending: owner sign-off** | requirements.md |
| 8 | the collection strategy is evaluated for technical **and legal** feasibility | **technical: met. Legal: not met** | collection permission is `unestablished` for all sources (`SC-01`) |

**Verdict: M00 is not yet passed.** Six of 8 criteria are met. To pass:

1. The owner signs off the requirements (criterion 7) and accepts or rejects ADR-003.
2. The owner decides the collection-permission question at least for **JORADP and DGI** (the P0 sources), recorded in `registry/sources.csv` (criterion 8, `SC-01`).
3. Recommended before M01, not strictly required: download one sample PDF from JORADP (2025/088) to verify INV-0002 and to check for a text layer.

M01 (legal data architecture) can begin its *design* work in parallel, because it does not collect anything. Its inputs from M00 are OBS-003 (single-language documents), `LD-02`/`LD-04` (versioning and status) and the taxonomy.
