# LD — Legal data rules

**What must be true of every legal record the platform stores or serves.** Cite by id.
Authority: ADR-002, which makes the platform a reliable source for research tools and AI consumers.

---

## LD-01 — Every record is traceable to an official publication · FAIL

**Rule.** No document, article or version is published through the API without a provenance chain:
source publication (institution, issue or URL, page), the original file's SHA-256 hash, the extraction run (parser and version, date) and the record.

**Why.** A provision that cannot be traced back to its Gazette page cannot be checked, and researchers cannot cite it.

## LD-02 — Historical states are never overwritten · HALT

**Rule.** An amendment, repeal or re-extraction creates a new version or relationship. A stored version, original file or extraction output is never modified in place or deleted.

**Why.** Temporal questions ("which text applied on date D?") become unanswerable, silently, the moment a state is overwritten.

## LD-03 — Original legal text is never rewritten by a machine · HALT

**Rule.** Original extracted text, normalised metadata, machine-generated output (summaries, translations, embeddings, classifications) and human corrections are stored in separate fields with their own provenance. Machine output never replaces or masquerades as the original wording.

**Why.** A plausible AI paraphrase stored as law is indistinguishable from the law to every downstream consumer.

## LD-04 — Legal status is never asserted without evidence · FAIL

**Rule.** Applicability (`in_force`, `repealed`, `amended`, effective dates) is returned only when it is backed by a recorded source. Otherwise it is `unknown` or `requires_validation`. The existence of a record does not imply it is in force. Publication date, entry-into-force date and end of validity are separate fields.

**Why.** Returning the wrong version of a law is the failure that "runs green and lies". It is worse than returning nothing.

## LD-05 — Document authority classes are never conflated · REJECT

**Rule.** Every document carries exactly one document type from `registry/taxonomy.yaml` and the authority class that comes with it (primary legislation · regulatory · consolidated · administrative guidance · jurisprudence · secondary). A consolidated code or a circular is never presented as the enacted instrument.

**Why.** A DGI consolidated code (OBS-007) and the Finance Law that amended it can disagree. The user must know which one they are reading.
