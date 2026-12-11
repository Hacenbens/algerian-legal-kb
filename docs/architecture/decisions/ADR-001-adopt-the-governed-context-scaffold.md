# ADR-001 — Govern the repository with four document kinds, a context router and two record series

| | |
|---|---|
| status | accepted |
| date | 2026-12-11 |
| supersedes | — |
| superseded by | — |
| rules created | PR-01 – PR-13, EV-01 – EV-05 |

## Context

algerian-legal-kb is developed with an AI agent that starts every session without
memory. Whatever it must know has to be findable from the repository, cheaply,
and in the right order. No measurement can settle how to organise that; it is a
choice.

## Options considered

1. **One large `CLAUDE.md`.** Simple. It grows into a summary, invariants get
   buried among detail, and it costs context on every task.
2. **Free-form `docs/`.** Familiar. Rules, explanations and procedures mix; rules
   get restated and drift; decisions live nowhere.
3. **Four document kinds + a small router** (RULE / KNOWLEDGE / WORKFLOW / RECORD),
   rules cited by id, records append-only, git history carrying the authority of
   each change. Proven in formation-scout (Compus_Preparation), where it survived
   deleting the whole implementation. Costs discipline on every change.

## Decision

Adopt option 3: `CLAUDE.md` routes, `rules/` holds rules by id, `docs/` holds
knowledge, `.claude/skills/` holds workflows, and `records/observations.md` plus
this series hold records; commits follow git-workflow strict mode.

## Consequences

- Easy: loading the minimum context for a task; tracing any change to its authority.
- Hard: every governing change goes through `amend-governance` → `audit-governance`
  → a referenced `governance` commit.
- The process and evidence rules this requires are `PR-01`–`PR-13` and
  `EV-01`–`EV-05`.

## Revisit when

The governance overhead measurably exceeds its value — e.g. governance commits
outnumber feature commits for a sustained period with no defect caught by the
audit. Record that as an observation first.
