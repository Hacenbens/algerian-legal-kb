# EV — Evidence rules

**What may be claimed, and what must be recorded.** Cite by id.

---

## EV-01 — A verified finding is recorded when it is verified · REJECT

**Rule.** A measurement that future reasoning, governance or implementation may
rely on is appended to `records/observations.md` **at the moment it is
verified** — with its decision, or status `open` if none is taken yet.

**Why.** A finding that lives only in a conversation gets re-derived, or worse,
silently contradicted.

**Workflow:** `.claude/skills/record-observation/`.

## EV-02 — An observation carries a count · REJECT

**Rule.** "Many", "most", "some" are not observations. `1,901 of 16,257 (11.7%)`
is. Every entry states its measurement, its method and what it was measured on.

**Rule.** A choice with no measurement to settle it is not an observation; it is
an ADR (`PR-07`).

## EV-03 — Records are append-only · HALT

**Rule.** A past observation or accepted ADR is **never edited**. A correction is a
new entry that **supersedes** the earlier one and links back.

**Rule.** Ids are sequential and never reused. A gap means a record was deleted.

## EV-04 — Verify before asserting · REJECT

**Rule.** A fact about the system, its data or its environment is checked against
the real thing before it is stated in a document, a commit or an answer.
Documentation and memory are not verification.

## EV-05 — Reality outranks its documentation · REVIEW

**Rule.** When the system or data disagrees with its documentation, **prefer what
was measured**, record the disagreement (`EV-01`), and route the documentation
fix through `amend-governance`.
