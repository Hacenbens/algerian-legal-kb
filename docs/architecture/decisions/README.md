# Architecture Decision Records

**RECORD.** An ADR exists for a decision that had **viable alternatives** and **no
measurement to settle it**. The observation ledger is the measurement-shaped half.

```
a measurement                → records/observations.md        (OBS-###)
a choice between viable      → docs/architecture/decisions/   (ADR-###)
options
```

## Index

| id | decision | status | date |
|---|---|---|---|
| [ADR-001](ADR-001-adopt-the-governed-context-scaffold.md) | Govern the repository with four document kinds, a context router and two record series | **accepted** | 2026-12-11 |
| [ADR-002](ADR-002-project-direction-for-milestone-00.md) | Cover Algerian business law in AR and FR, with hybrid validation, for research and AI consumers | **accepted** | 2026-12-11 |
| [ADR-003](ADR-003-pilot-vertical-fiscal-first.md) | Build the first vertical slice on fiscal legislation | **accepted** | 2026-12-11 |
| [ADR-004](ADR-004-grant-automated-collection-joradp-dgi.md) | Grant automated collection from JORADP and DGI | **accepted** | 2026-12-11 |
| [ADR-005](ADR-005-split-collection-and-reuse-permission.md) | Split collection permission into access, collection and reuse | rejected | 2026-12-11 |
| [ADR-006](ADR-006-legal-document-identity-model.md) | Identify legal texts at four levels with a canonical language-neutral URI | **accepted** | 2026-12-11 |

## When to write one

| write an ADR | do not |
|---|---|
| a tool, library or protocol was chosen over a named alternative | a measurement settled it → ledger |
| a boundary was fixed (which component owns what) | it is a rule → `rules/` |
| a decision was taken **against** the obvious option | it is an explanation → `docs/` |
| a decision was deferred, and the deferral is itself a choice | it is a recurring procedure → `.claude/skills/` |

**Test:** could a competent engineer have reasonably chosen otherwise? If yes, and
no count decides it, it is an ADR.

## Status vocabulary

`proposed` · `accepted` · `superseded` (link the successor) · `rejected` (kept —
rejected options get re-proposed) · `deprecated`.

## Template

```markdown
# ADR-NNN — <the decision, as a decision>

| | |
|---|---|
| status | proposed \| accepted \| superseded \| rejected \| deprecated |
| date | YYYY-MM-DD |
| supersedes | ADR-NNN, or — |
| superseded by | ADR-NNN, or — |
| rules created | XX-NN, or — |

## Context
What forced a choice. Why no measurement can settle it.

## Options considered
Each with why it was viable and what it would cost. One option is not a decision.

## Decision
One sentence, imperative.

## Consequences
What this makes easy, hard, and forecloses. Anything that must now **always**
hold becomes a rule in `rules/`, cited here.

## Revisit when
The condition that would reopen this.
```

## Numbering

Sequential, zero-padded, **never reused**. An accepted ADR is never edited; it is
superseded (`EV-03`). **Never invent a rationale retroactively** for a decision
whose reasoning is lost — record it as lost.
