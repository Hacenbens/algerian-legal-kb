# ADR-006 — Identify legal texts at four levels (work, expression, manifestation, item) with a canonical, language-neutral URI

| | |
|---|---|
| status | **proposed** — awaiting the project owner's acceptance (`PR-01`) |
| date | 2026-12-11 |
| supersedes | — |
| superseded by | — |
| rules created | — (on acceptance: an `ID` rule domain, see Consequences) |

## Context

M01 investigation I-01 asks how a legal text is identified independently of its PDFs, language editions and consolidated copies. The evidence:

- One text has several copies: JORA Arabic, JORA French, an MJ PDF, and for codes a consolidated edition (OBS-007, OBS-015). Served files change after publication (OBS-013).
- Numbered texts are `type + YY-N`, and the number repeats across types: Loi 22-07 and Décret exécutif 22-07 (OBS-021).
- Arrêtés and décisions have no number (66 of 66), and (type, date) collides (OBS-022).
- The French edition is a declared translation of the Arabic original (OBS-023).
- The Arabic text does not reliably yield the reference number (OBS-024), and some texts exist in one language only (OBS-003).

## Options considered

1. **File-centric identity** (one PDF or URL is the document). Simple, but contradicted by the evidence: one text has ≥ 3 copies, files change, and editions differ in language and authority.
2. **Natural key (type, number) as the primary key.** Readable and matches citation practice (OBS-021). It cannot identify the 66 of 66 unnumbered acts (OBS-022), and a key that encodes data breaks when that data is corrected.
3. **Four FRBR levels, a surrogate key, and a canonical URI derived from the natural citation.**
   *Work* (the legal act) → *Expression* (a language version, original or translation, at a version date) → *Manifestation* (a published embodiment: JORA issue, MJ copy, DGI edition) → *Item* (one stored file, identified by its SHA-256). Each level has an immutable surrogate key. The Work also gets a readable URI built from the taxonomy type, the year and the number, or, for unnumbered acts, the date, the issuer and an ordinal.
4. **The full Akoma Ntoso / ELI naming convention** (`/akn/dz/act/…!main`). Interoperable, but heavier (component and portion naming). Not needed until data is exchanged with other systems. The URIs of option 3 use the same components, so a mapping stays possible.

## Decision (proposed)

Adopt option 3. The scheme is specified in `docs/milestones/m01/i01-document-identity.md`.

## Consequences

- Each Work has exactly one canonical URI. URIs are never reused or re-pointed. A corrected identity creates an alias to the new URI.
- Type is always part of a Work identity (OBS-021). Unnumbered acts need the issuer and a first-publication ordinal (OBS-022), so issuer extraction becomes an M03 requirement.
- Each Expression records `is_original` (Arabic for JORA, OBS-023) and `translation_of`. A Work may have a single Expression (OBS-003).
- Arabic-to-French linking uses publication evidence (same JORA issue and position) or human validation, never a reference-number match in Arabic text (OBS-024).
- Consolidated editions (DGI codes) are not Works. They are Compilations, linked to the Works they consolidate (`LD-05`).
- On acceptance, these invariants become rules `ID-01` – `ID-03` in a new identity rule domain: URIs immutable and never reused, type mandatory in Work identity, Item = SHA-256.

## Revisit when

Data must be exchanged in Akoma Ntoso or ELI (switch to option 4 through the mapping), or the measured share of texts that cannot be assigned an identity under this scheme becomes material.
