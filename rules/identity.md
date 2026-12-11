# ID — Identity rules

**How legal texts and files are identified.** Cite by id. Authority: ADR-006. Specification: `docs/milestones/m01/i01-document-identity.md`.

---

## ID-01 — Canonical URIs are immutable and never reused · HALT

**Rule.** Once assigned, a Work, Expression, Manifestation, Gazette issue or Compilation URI is never changed, re-pointed to another entity or reused. A corrected identity gets a new URI plus an alias from the old one.

**Why.** Researchers and AI consumers cite these URIs. A URI that silently changes meaning corrupts every citation made with it.

## ID-02 — A Work's identity always includes its type · REJECT

**Rule.** A Work URI contains the document type from `registry/taxonomy.yaml`. A number alone (`22-07`) is never used to identify a text. The 4-digit year is taken from the text's recorded date, never inferred from the 2-digit prefix alone.

**Why.** The same number designates different texts under different types (OBS-021). Unnumbered acts cannot be keyed on (type, date) (OBS-022).

## ID-03 — A stored file is identified by its SHA-256 · HALT

**Rule.** An Item (collected file) is identified by the SHA-256 of its bytes, recorded at collection (`registry/collected-files.csv`). Two different hashes are two different Items, even when they come from the same URL.

**Why.** Served files change after publication (OBS-013). Only the hash ties an extracted record to the exact bytes it came from (`LD-01`, `SC-03`).
