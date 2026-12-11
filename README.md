# Algerian Legal Knowledge Base

A **traceable, bilingual (Arabic / French), version-aware knowledge base of Algerian financial, commercial and business law**, built to be served through an API to a research team and to AI applications (RAG, agents).

> We are not building a database of legal documents. We are building a traceable representation of the Algerian legal system, its evolution and its relationships.

Every statement in this repository is backed by a recorded measurement or a recorded decision. Nothing here is legal advice. See [Disclaimer](#disclaimer).

---

## Contents

- [Project status](#project-status)
- [Where to start](#where-to-start)
- [How the repository is organised](#how-the-repository-is-organised)
- [The milestones](#the-milestones)
- [How decisions and evidence are recorded](#how-decisions-and-evidence-are-recorded)
- [Key findings so far](#key-findings-so-far)
- [Running the checks](#running-the-checks)
- [Contributing](#contributing)
- [Licence](#licence)
- [Disclaimer](#disclaimer)

---

## Project status

| | |
|---|---|
| **Current milestone** | **M01 — Legal data architecture** (I-01 done, I-02 to I-06 next) |
| Milestone 00 | ✅ accepted on 2026-12-11 |
| Sources registered | 10 official institutions, collection permitted for 2 (JORADP, DGI) |
| Documents inventoried | 22 (5 content-verified) |
| Files collected | 14 Gazette PDFs; the binaries are not in git, but their hashes and provenance are |
| Evidence and decisions | 24 observations · 6 architecture decisions · 29 rules |

## Where to start

| you want to… | read |
|---|---|
| understand the goal and scope in 2 minutes | [docs/business/project-purpose.md](docs/business/project-purpose.md) |
| see the whole plan and where we are | [docs/project-plan.md](docs/project-plan.md) |
| review a milestone's results | [Milestone 00](docs/milestones/m00/README.md) · [Milestone 01](docs/milestones/m01/README.md) |
| check what was actually measured | [records/observations.md](records/observations.md), the evidence ledger (`OBS-###`) |
| see why a choice was made | [docs/architecture/decisions/](docs/architecture/decisions/README.md) (`ADR-###`) |
| know what must always hold | [rules/](rules/README.md) |
| see which sources and documents are covered | [registry/](registry/) (CSV and YAML, machine-readable) |
| know what is still owed | [docs/open-work.md](docs/open-work.md) |

## How the repository is organised

```
.
├── README.md                    ← you are here
├── CLAUDE.md                    router for the AI agent working on the repo (rules always in force, routing table)
│
├── docs/                        KNOWLEDGE: what you need to know
│   ├── business/project-purpose.md   the question the project answers, audience, scope, constraints
│   ├── project-plan.md               milestones M00–M08, acceptance criteria, quality metrics
│   ├── milestones/
│   │   ├── m00/                      Milestone 00 deliverables (charter, taxonomy, sources, inventory, requirements, recon)
│   │   └── m01/                      Milestone 01 investigations (I-01 document identity, …)
│   ├── architecture/decisions/       ADR series: one file per decision, with the options considered
│   └── open-work.md                  everything still owed, with its next step
│
├── rules/                       RULES: what must be true, cited by id
│   ├── legal-data.md                 LD: provenance, no overwriting, no machine rewriting, legal status, authority classes
│   ├── collection.md                 SC: collection permission, TLS, preserving originals
│   ├── identity.md                   ID: immutable URIs, type in identity, files by hash
│   ├── evidence.md                   EV: what may be claimed and how it is recorded
│   └── process.md                    PR: decision rights, change control, commits
│
├── records/observations.md      RECORDS: append-only evidence ledger (OBS-001 …)
│
├── registry/                    machine-readable data (operative: it wins over prose)
│   ├── taxonomy.yaml                 9 legal domains, 39 subdomains, 17 document types, 6 authority classes
│   ├── sources.csv                   10 institutional sources: discovery method, languages, permission, evidence
│   ├── document-inventory.csv        22 pilot documents with verification and collection status
│   └── collected-files.csv           every collected file: URL, SHA-256, size, retrieval time, text-layer state
│
├── scripts/derive_work_uri.py   derives each document's canonical identifier (ADR-006)
├── tests/                       pytest; each test is named after the observation it pins
│
├── data/originals/              collected PDFs (git-ignored; provenance in registry/collected-files.csv)
├── .claude/skills/              agent workflows: record-observation, amend-governance, audit-governance
├── .github/                     pull-request template
└── .gitworkflow.yml             commit convention (strict mode)
```

**The rule behind the layout:** every governing file is exactly one of four kinds, and each kind has its own place.

| kind | question it answers | where |
|---|---|---|
| **Rule** | what must be true | `rules/` |
| **Knowledge** | what you need to know | `docs/` |
| **Record** | what was measured or decided | `records/observations.md`, `docs/architecture/decisions/` |
| **Workflow** | how recurring work is done | `.claude/skills/` |

Where a prose document and a CSV/YAML file in `registry/` disagree, the **machine-readable file wins** and the difference is a defect.

## The milestones

| | milestone | delivers | accepted when | status |
|---|---|---|---|---|
| **M00** | [Research and scope](docs/milestones/m00/README.md) | charter, taxonomy, source registry, document inventory, requirements, source reconnaissance | a defined, prioritised collection of real documents to ingest | ✅ **accepted** |
| **M01** | [Legal data architecture](docs/milestones/m01/README.md) | conceptual model, ERD, data dictionary, PostgreSQL schema | a law, its articles, amendments and historical versions can be represented without losing their relationships | 🔄 **in progress** |
| M02 | Source ingestion pipeline | connectors, downloaders, document registry, duplicate detection, monitoring | a newly published document is collected and registered automatically | ⏳ |
| M03 | Processing and extraction | text extraction, OCR, Arabic/French processing, article detection | a document becomes structured records that keep article references and pages | ⏳ |
| M04 | Normalisation and versioning | references, amendments, repeals, temporal validity, human validation | the version of an article applicable at a date can be reconstructed when the evidence supports it | ⏳ |
| M05 | Database and search | relational store, full-text and semantic search | retrieval by reference, keyword and meaning | ⏳ |
| M06 | API | REST endpoints for documents, articles, history, amendments, search | another application uses the knowledge base without touching the database | ⏳ |
| M07 | Quality and legal validation | accuracy, traceability, consistency checks | every published record has verifiable provenance and a validation status | ⏳ |
| M08 | Deployment and maintenance | Docker, schedules, monitoring, backups | runs continuously and takes in new law without manual rebuilds | ⏳ |

**Milestone 01 investigations:**

| | question | status |
|---|---|---|
| [I-01](docs/milestones/m01/i01-document-identity.md) | How is a legal text identified independently of its PDFs, languages and consolidated copies? | ✅ done (ADR-006) |
| I-02 | How are articles, paragraphs and *quoted provisions of other texts* represented? | next |
| I-03 | How are enactment, publication, entry into force, amendment and repeal dates kept apart? | |
| I-04 | How are amendments represented (insertion, replacement, partial "sans changement", repeal)? | |
| I-05 | How are Arabic (original) and French (translation) editions linked when one may be missing? | |
| I-06 | How is provenance kept from the PDF through extraction to the API answer? | |

Two **test datasets** drive M01: the **Finance Law 2026** (Loi n° 25-17, 176 articles, many partial amendments to other codes) and the **Code de commerce** (Ordonnance 75-59 and its 5 amending texts, 1975–2022).

## How decisions and evidence are recorded

- **Observations (`OBS-###`)** record what was *measured*, always with a count, the exact method and the source. They are append-only: a wrong observation is never edited but *superseded* by a new one (for example, OBS-016 corrects OBS-002).
- **Architecture decisions (`ADR-###`)** record *choices* between viable options, including those that were rejected (ADR-005).
- **Rules (`LD-01`, `SC-02`, …)** are what must always hold. They are created from an accepted ADR or an observation, and are cited by id, never copied.
- **Commits** follow a strict convention: each commit says what changed, why, and which `Refs:` (rule, ADR or observation) allowed it. A hook rejects commits whose references do not exist.

The five rules that apply to every task:

| id | rule |
|---|---|
| [LD-01](rules/legal-data.md) | every published record traces to an official publication (source, issue, page, file hash, extraction run) |
| [LD-02](rules/legal-data.md) | historical states are never overwritten |
| [LD-03](rules/legal-data.md) | original legal text is never rewritten by a machine |
| [LD-04](rules/legal-data.md) | legal status (in force, repealed, dates) is never asserted without a recorded source |
| [SC-02](rules/collection.md) | TLS certificate verification is never disabled |

## Key findings so far

From [the evidence ledger](records/observations.md):

- **The Official Gazette (JORADP) can be collected by enumeration.** PDFs follow `FTP/JO-FRANCAIS/{year}/F{year}{issue}.pdf` and `FTP/jo-arabe/…/A….pdf` (OBS-001).
- **The Arabic edition is the original; French is a declared translation** (OBS-023). Arabic PDFs were not found online for the 1962–1963 issues tested (OBS-003, OBS-016).
- **Issues up to 1996 are scanned images** that need OCR; from 2005 onward they have a text layer (OBS-018).
- **Arabic text layers need normalisation**: numbers come out reversed, characters use presentation forms, and one 2005 issue is unreadable (OBS-020, OBS-024).
- **A Finance Law amends other codes in fragments** ("sans changement jusqu'à…", 351 occurrences in Law 25-17), so an amended article cannot be rebuilt from the amending law alone (OBS-013).
- **A number alone does not identify a text**: Loi 22-07 and Décret exécutif 22-07 are different texts (OBS-021), and arrêtés have no number at all (OBS-022).

## Running the checks

Requirements: Python ≥ 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
# unit tests (identity scheme)
uv run --no-project --with pytest python -m pytest -q tests/

# canonical identifiers for every inventoried document
python3 scripts/derive_work_uri.py registry/document-inventory.csv

# governance audit: every cited rule, ADR and observation resolves, and the docs are consistent
python3 .claude/skills/audit-governance/scripts/checks.py
```

## Contributing

1. Read [CLAUDE.md](CLAUDE.md) §3 (rules always in force) and the routing row for your task.
2. Work on a branch (`feat/…`, `docs/…`, `data/…`). `main` is protected.
3. Measured something new? Append an `OBS-###` entry to [records/observations.md](records/observations.md) before using it.
4. Made a choice between options? Write an `ADR-###` before the change it justifies.
5. Commit with `type(scope): summary` and a `Refs:` trailer citing the rule, ADR or observation. Open a pull request; the project owner merges.

## Licence

- **Code** (`scripts/`, `tests/`, `.claude/skills/**/scripts/`): [MIT](LICENSE).
- **Documentation and registry data** (`docs/`, `rules/`, `records/`, `registry/`, this README): [CC BY 4.0](LICENSE-DOCS.md).
- **Algerian legal texts are not included in this repository.** The collected PDFs stay local (`data/originals/`, git-ignored). Only their public URLs, hashes and metadata are published here. The texts remain subject to the terms of their publishers (SGG/JORADP, DGI, …).

## Disclaimer

This is a research and engineering project. It does not provide legal advice. Extracted or machine-processed text is not the official text: the authoritative source is always the *Journal officiel de la République algérienne* (Arabic original). Legal status is reported only where a recorded source supports it.
