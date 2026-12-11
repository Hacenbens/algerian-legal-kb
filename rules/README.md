# Rules — what must be true

**This directory holds RULES only: statements that must not be violated.**
Nothing here explains, and nothing here is a procedure.

| kind | question | lives in |
|---|---|---|
| **RULE** | what must be true | **`rules/`** ← you are here |
| **KNOWLEDGE** | what Claude needs to know | `docs/` |
| **WORKFLOW** | how recurring work is performed | `.claude/skills/` |
| **RECORD** | what was measured or decided | `records/observations.md` · `docs/architecture/decisions/` |

## How rules are written here

Every rule has:

- a **stable id** — `<PREFIX>-NN` heading (`## PR-01 — <title> · <SEVERITY>`).
  Cite the id; never restate the rule text. Ids are never reused.
- a **statement** — imperative, testable, one sentence.
- **why** — the failure it prevents. A rule without its failure gets optimised
  away by someone who cannot see the cost.
- **evidence** where one exists — an `OBS-###` or `ADR-###`.

## Rule domains

| prefix | domain | file |
|---|---|---|
| `PR` | **Process** — decision rights, change control, safety, disclosure, skills, the loop, commits | `process.md` |
| `EV` | **Evidence** — what may be claimed, and what must be recorded | `evidence.md` |
| `LD` | **Legal data** — provenance, versioning, original text, legal status, authority class | `legal-data.md` |
| `SC` | **Source collection** — permission, transport security, preserving originals | `collection.md` |
| `ID` | **Identity** — immutable URIs, type in Work identity, files by hash | `identity.md` |

**A new domain is created when the first rule for it exists** — never empty.
Typical later domains: data integrity (`DI`), identity (`ID`), architecture
(`AR`), naming (`NM`), security (`SE`). More than ~7 domains is a signal that
some "rules" are actually knowledge.

## Always in force

The rules restated in `CLAUDE.md` §3. **They are the only duplication permitted.**

## Severity

| level | meaning | on violation |
|---|---|---|
| **HALT** | the premise is wrong | stop; do not proceed or auto-correct |
| **FAIL** | the run must not produce output | fail loudly, naming the rule |
| **REJECT** | the work is not done | fix before proceeding |
| **REVIEW** | a human must decide | surface it; do not decide alone |

## When a rule and reality disagree

A rule is wrong only when an **observation contradicts it** — measured, counted,
recorded. Not when it is inconvenient. The procedure is a workflow:
`.claude/skills/amend-governance/`. Precedence: `PR-03`.
