# Milestone 00 — Research and scope definition

> **Status: ACCEPTED by the project owner on 2026-12-11** (`PR-01`). The verdict below is the evidence it was accepted on.

**KNOWLEDGE.** Entry point for M00. Plan: `docs/project-plan.md`. Scope decisions: ADR-002. Pilot order: ADR-003 (accepted). Collection permission: ADR-004.

## Deliverables

| id | deliverable | file(s) | status |
|---|---|---|---|
| D00.01 | Project charter | [charter.md](charter.md) | done |
| D00.02 | Legal domain taxonomy | `registry/taxonomy.yaml` + [taxonomy.md](taxonomy.md) | done (v0.2.0) |
| D00.03 | Institutional source registry | `registry/sources.csv` + [source-registry.md](source-registry.md) | done (10 sources) |
| D00.04 | Legal document inventory | `registry/document-inventory.csv` + [document-inventory.md](document-inventory.md) | done (22 documents) |
| D00.05 | Requirements specification | [requirements.md](requirements.md) | done; approved by the owner on 2026-12-11 |
| D00.06 | Source reconnaissance report | [reconnaissance-report.md](reconnaissance-report.md) | done; JORADP sample analysed (OBS-012, OBS-013) |

## Acceptance check (2026-12-11, revised after the owner's decisions)

| # | criterion | verdict | evidence |
|---|---|---|---|
| 1 | every priority domain has a defined classification | **met** | `registry/taxonomy.yaml`: TAX, PUB, COM, BNK, INV with subdomains |
| 2 | each priority domain has at least one institutional source | **met** | `registry/sources.csv`: TAX→DGI/JORADP, PUB→JORADP/DGPP, COM→MJ/CNRC, BNK→BOA, INV→AAPI |
| 3 | primary legislation is distinguished from guidance and consolidated codes | **met** | authority classes in the taxonomy; `LD-05` |
| 4 | the inventory contains real, identifiable documents | **met** | 22 rows: 2 content-verified (OBS-012), 14 with verified URLs, 5 listed by an official source with their Gazette issue (OBS-015), 1 still to identify. Every priority domain has ≥ 2: TAX 9, PUB 2, COM 6, BNK 4, INV 2 |
| 5 | Arabic and French collection requirements are documented | **met** | requirements.md (NFR-03, bilingual section); OBS-003, OBS-007 |
| 6 | we understand how the main sources expose and update documents | **met for P0, partial for P1/P2** | OBS-001 – OBS-011; JORADP text layer confirmed (OBS-013) |
| 7 | functional and non-functional requirements are agreed | **met** | approved by the owner in writing, 2026-12-11 |
| 8 | the collection strategy is evaluated for technical **and legal** feasibility | **met for the P0 sources** | technical: OBS-001 – OBS-013; legal: no published terms (OBS-014), so collection is granted by the owner for JORADP and DGI (ADR-004); P1/P2 stay `unestablished` |

**Verdict: all 8 criteria are met** (re-checked 2026-12-11 against the registry files). M00 is **ready for the owner's acceptance** (`PR-01`).

Weakest points, recorded rather than hidden: criterion 6 is fully met only for the P0 sources; criterion 8's legal basis is the owner's decision, not published terms (OBS-014).

Still open, and none of it blocks M00:

- Text-layer checks for DGI, BoA and MJ, and inspection of Customs and the Ministry of Commerce (P2), are carried in `docs/open-work.md`.
- Collection permission for the P1/P2 sources is `unestablished`. It is needed before those sources are automated in later phases.

**Inputs to M01** (legal data architecture): single-language documents (OBS-003); separate enactment and publication dates (OBS-012, `LD-04`);
quoted code articles and partial amendments ("sans changement"), which make an amended article's new text depend on its base text (OBS-013); the taxonomy; `LD-02`.
