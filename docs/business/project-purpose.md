# Project purpose

**KNOWLEDGE.** Why algerian-legal-kb exists. The scope test of `PR-06` reads this file.

## 1. The question

What does Algerian financial, commercial and business law say on a given point, in which official text and which version, and how has it changed over time? Every answer is traceable to the official publication.

## 2. For whom

- **The research team**, who need to find, cite, compare and trace Algerian legal provisions in Arabic and French.
- **AI applications** (RAG, agents, legal assistants) built by the team, which need structured, source-grounded and version-aware legal data through a stable API.

Scope decisions: ADR-002.

## 3. What success looks like

A documented REST API from which a researcher or an application can retrieve a document or article by reference, keyword or meaning. Each result carries its official source citation (institution, Gazette issue, page), its version history and an explicit validation and legal status (`LD-01`, `LD-04`).
Quality targets per milestone are in `docs/project-plan.md` §3. The first numeric target, 100% of published records with provenance, is set by `LD-01`.

## 4. Out of scope

- **Legal advice** or recommendations on what a person or organisation should do.
- **Interpretation presented as law.** Machine summaries or explanations are stored and served as machine output, never as the legal text (`LD-03`).
- Legal domains outside business, financial and commercial law (for example criminal or family law), except as context.
- A chatbot as the product. The product is the knowledge base and its API; assistants are consumers.

## 5. Constraints

- Sources: official Algerian institutions only (`registry/sources.csv`). Third-party legal sites are not sources of record.
- Collection permission must be established per source before automated collection (`SC-01`). It is currently unestablished for every source.
- Languages: Arabic and French, with right-to-left text, and with editions that may be missing in one language (OBS-003).
- Human validation capacity bounds the publication rate (hybrid pipeline, ADR-002).
