# PR — Process rules

**Decision rights, change control and safety.** Cite by id.

This domain outranks every other. A correct change that nobody was authorised to
make is still a governance failure.

---

## PR-01 — Decision rights · HALT

**Rule.** These decisions are not the agent's to make.

| decision | who |
|---|---|
| implementation mechanics that preserve declared meaning | agent, alone |
| recording an observation with its count | agent, alone — and **required** (`EV-01`) |
| **overriding or relaxing a rule in `rules/`** | **human**, and the rule changes in writing first (`PR-02`) |
| **merging to a protected branch, releasing, deleting history** | **human** |
| **adding a source, or changing its priority or `collection_permission`** (`SC-01`) | **human** |
| **accepting an ADR, accepting a milestone, changing the scope** (ADR-002) | **human** |
| **marking a legal record as validated or setting its legal status** (`LD-04`) | **human** (hybrid pipeline) |
| **downloading documents from a source** before its permission is established | **human**, per request |
| **adding a runtime dependency or infrastructure component** | **human**, via an ADR |

**Rule.** Approval in one context does not extend to the next.

## PR-02 — Governance changes before the thing it governs · HALT

**Rule.** A rule is changed in `rules/` **first**, then the thing it governs.
Never the reverse.

**Rule.** A rule is wrong only when an **observation contradicts it**. Not when it
is inconvenient, and not on a reviewer's opinion.

**Rule.** Superseded rule text is **replaced, not left ambiguous** — two documents
that can disagree eventually will.

**Workflow:** `.claude/skills/amend-governance/`.

## PR-03 — Precedence when documents conflict · REVIEW

**Rule.** A conflict between documents is itself a defect: record it (`EV-01`),
then resolve upward.

```
rules/  ►  docs/business  ►  docs/architecture  ►  docs/**  ►  records  ►  implementation
```

Within `rules/`: `PR ► EV ►` then other domains in the order of `rules/README.md`.

**Rule.** Where a prose document and a machine-readable artefact describe the same
contract, **the machine-readable one is operative** and the difference is a defect.

## PR-04 — Irreplaceable artefacts are never deleted · HALT

**Rule.** Never delete, overwrite or regenerate without explicit human instruction:

| artefact | why |
|---|---|
| `records/observations.md` | the append-only audit trail (`EV-03`) |
| `docs/architecture/decisions/` | the decision trail (`EV-03`) |
| collected original files and their hashes (store chosen in M02) | the evidence behind `LD-01`; sources replace files in place (`SC-03`) |
| `registry/` | the operative source registry, taxonomy and inventory |
| validation records (from M04) | human judgements that cannot be regenerated |

**Rule.** Before a destructive change, a safety tag is created
(`git tag -a pre-<what>-<date>`).

## PR-05 — Work is done only when it is re-checkable · REJECT

**Rule.** Before calling anything done, answer in writing:

> **Could a reader who has never seen this conversation re-check this decision
> from the recorded evidence alone — without re-deriving it, and without reading
> implementation code?**

**Rule.** None of these constitutes done: the tests pass (tests pin behaviour, not
meaning); it ran green; the output looks plausible; the code is commented; a
finding was acted on but not recorded; a reviewer approved it.

## PR-06 — Scope is not silently widened or narrowed · REJECT

**Rule.** Breadth is a cost, not a feature. Work that does not serve the question
in `docs/business/project-purpose.md` is recorded (`EV-01`) and left alone.

## PR-07 — The separation of document kinds is maintained · REJECT

**Rule.** Every governing document is exactly one of RULE (`rules/`), KNOWLEDGE
(`docs/`), WORKFLOW (`.claude/skills/`) or RECORD (`records/observations.md`,
`docs/architecture/decisions/`).

**Rule.** A rule is **cited by id, never restated.** The only permitted
duplication is `CLAUDE.md` §3.

**Rule.** A citation names the rule the statement actually relies on. An id that
exists but is not the one invoked is a **false authority**.

**Rule.** A knowledge document that states a new rule has found a gap in
`rules/` — fill the gap, then cite it.

**Rule.** Records are **append-only**: a record cannot become wrong, only
superseded (`EV-03`). An ADR whose consequence must always hold creates a rule,
and cites it.

## PR-08 — A skill is promoted from observed practice, never designed ahead of it · REJECT

**Rule.** A procedure becomes a skill only after it has been **performed**, has
**recurred**, and has **stopped changing**: `perform → recur → stabilise → promote`.

**Rule.** A skill carries a status: `observed` (performed before or since it was
written) or `provisional` (never executed — its first real run corrects it).

**Rule.** No skill is created for a domain in which no practice has occurred.
An empty domain is a correct result.

## PR-09 — Every governing artefact is progressively disclosed · REJECT

**Rule.** Every governing artefact has an **entry point that routes** and **detail
loaded on demand**: `CLAUDE.md` → `rules/`, `docs/`, skills; `rules/README.md` →
domain files; a skill's SKILL.md → its references/.

**Rule.** An entry point states *what exists and when to load it*, by **path and
condition** ("need X? read Y"). It does not contain the detail it routes to.

**Rule.** This constrains growth; it does not mandate retrofit. Restructure an
artefact only when its entry point **stops routing**.

## PR-10 — Every skill declares its domain and a five-part anatomy · REJECT

**Rule.** Every skill states: **domain** (by the artefact it operates on),
**TRIGGER**, **INPUT**, **WORKFLOW**, **OUTPUT**, **DONE CONDITION**.

**Rule.** Layout: a SKILL.md always; `references/`, `templates/`, `scripts/` only
when there is something to put in them — **never scaffolded empty**.

## PR-11 — Governance does not live in implementation · REJECT

**Rule.** A rule of this project exists in `rules/`. Implementation may
**enforce** governance; it never **defines** it. A fundamental rule must not exist
only in code, tests, comments, a notebook, a command or a conversation.

**Rule.** Where implementation enforces something `rules/` does not state, the gap
is in `rules/` — fill it before changing the implementation (`PR-02`).

## PR-12 — Each transition in the governance loop has one owner · HALT

| step | owner | may | may not |
|---|---|---|---|
| **evidence** | `record-observation` | record what was measured | change any governing file |
| **authority** | `amend-governance` | change a governing file, once classified | invent authority |
| **coherence** | `audit-governance` | report defects, name the next workflow | repair anything it audits |
| **history** | `git-workflow` (strict) | commit the change with its references | commit a governance change the audit has not passed |

**Rule.** Evidence does not become authority on its own. A check does not become
a repair.

## PR-13 — A commit answers what changed, what allowed it, and what it refers to · REJECT

**Rule.** Every commit message answers: **what changed** (substance, not file
list), **what allowed it** (observation, decision, rule or explicit instruction),
**what it refers to** (a `Refs:` trailer of ids that resolve at that revision).

**Rule.** A governance change is committed only after `audit-governance` reports
`PASS` or `PASS WITH KNOWN GAPS`, typed `governance`, never `fix`/`chore`/`refactor`.

**Convention:** the global git-workflow skill (~/.claude/skills/git-workflow/references/strict-mode.md).
Enforced by the commit-msg hook configured in `.gitworkflow.yml`.
