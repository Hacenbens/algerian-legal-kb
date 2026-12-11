# D00.01 — Project charter

**KNOWLEDGE.** Milestone 00 deliverable.

## Objective

A bilingual (Arabic/French) legal knowledge infrastructure for Algerian financial, commercial and business legislation, exposed through an API.
It serves two purposes: **legal research infrastructure** (find, understand, reference, compare and trace provisions) and **AI knowledge infrastructure** (reliable, structured, source-grounded data for RAG and agents). Decision: ADR-002.

## Confirmed decisions (ADR-002)

| dimension | decision |
|---|---|
| legal scope | financial + commercial + business legislation |
| languages | Arabic and French |
| collection and processing | automated |
| validation | human-in-the-loop |
| API consumers | research tools + AI applications |
| architecture philosophy | API-first, source-grounded, version-aware |

## Boundaries

| | in scope |
|---|---|
| legal **content**: what the law says | **yes**, the core |
| legal **interpretation**: what a provision means in context | tools that support it, served as machine or secondary output (`LD-03`, `LD-05`) |
| legal **advice**: what someone should do | **no** |

Official legislation is kept distinct from consolidated codes, administrative guidance and commentary (`LD-05`).

## Stakeholders

| role | interest | decisions |
|---|---|---|
| project owner | direction, scope, acceptance | the decisions listed in `PR-01` |
| research team | API consumers; reviewers of validated records | validation of legal records |
| AI application builders | consumers of structured exports and search | — |
| institutional publishers (SGG/JORADP, DGI, BoA, …) | sources of record | collection permission (`SC-01`) |

## Core principles and the rules that enforce them

| principle | rule |
|---|---|
| source fidelity | `LD-01` |
| temporal accuracy | `LD-02`, `LD-04` |
| structural integrity, authority classes | `LD-05` |
| no machine rewriting of law | `LD-03` |
| reproducible, preserved collection | `SC-03` |
| human validation | ADR-002 (hybrid pipeline) |
