# ADR-002 — Cover Algerian business law in Arabic and French, with hybrid validation, for research and AI consumers

| | |
|---|---|
| status | accepted |
| date | 2026-12-11 |
| decided by | the project owner (human), in the planning conversation of 2026-12-11 |
| supersedes | — |
| superseded by | — |
| rules created | LD-01, LD-02, LD-03, LD-04, LD-05 |

## Context

Milestone 00 needed four scoping decisions before any source could be prioritised.
Each had viable alternatives, and no measurement could settle them; they encode what the team needs.

## Options considered

| dimension | options offered | chosen |
|---|---|---|
| legal scope | financial only · all Algerian legislation · financial + commercial + business | **financial + commercial + business** |
| languages | AR + FR equally · AR first · FR first | **Arabic and French, equally, from day one** |
| pipeline automation | hybrid (automated collection and extraction, human validation) · fully automated with flagged exceptions · manual first | **hybrid** |
| API purpose | legal research · AI / RAG · both, with research reliability as the foundation | **both, research reliability first** |

## Decision

Build a bilingual (AR/FR) knowledge base of Algerian financial, commercial and business legislation.
Collect and extract automatically, have a human validate before publication, and serve research tools and AI applications through one API.

## Consequences

- Every artefact (registry, model, index, API) must handle both languages and right-to-left text from the start.
- A human validation workflow is on the critical path to publishing any record. Automated output is never authoritative on its own.
- Because AI consumers are first-class, original text, machine output and human corrections must stay separate. This is the source of the always-in-force rules in `rules/legal-data.md`.
- Out of scope: legal advice, and interpretation presented as law (see `docs/business/project-purpose.md`).

## Revisit when

The team's research needs change in domain or language, or human validation capacity is measured as the throughput bottleneck.
