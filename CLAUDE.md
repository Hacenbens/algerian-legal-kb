# algerian-legal-kb — Context Router

**Layer 0.** Project identity, the rules that always apply, how to find
everything else, and what you may not do. Deliberately small and stable.

**It is not a summary of the project and must not grow into one.**
Do not read `docs/` or `rules/` front to back.

---

## 1. The four kinds of governing document

Every governing document in this repository is **exactly one** of these
(`PR-07`). A document that mixes them cannot be governed: a rule buried in an
explanation reads as advice, a procedure written as a principle gets argued with
instead of followed, and a decision recorded nowhere gets silently re-made
differently.

| kind | question | lives in | cite it by |
|---|---|---|---|
| **RULE** | what must be true | `rules/` | **id** — `PR-01`, `EV-02` |
| **KNOWLEDGE** | what Claude needs to know | `docs/` | path |
| **WORKFLOW** | how recurring work is performed | `.claude/skills/` | name |
| **RECORD** | what was measured or decided, and on what basis | adjacent to its subject | `OBS-###` · `ADR-###` |

| record series | triggered by | lives in |
|---|---|---|
| observation ledger | a **measurement** — `EV-02` requires a count | `records/observations.md` |
| ADR series | a **choice** between viable options, with no measurement to settle it | `docs/architecture/decisions/` |

**Rules are cited, never restated** (`PR-07`). The rules in §3 are the only
duplication permitted anywhere in this repository.

## 2. Project identity

<!-- FILL: ≤ 10 lines. The one question this project answers, for whom, and its
current status. Detail belongs in docs/business/project-purpose.md. -->

**The governing principle:**

> **The fundamental rules of this project must never have to be inferred from
> implementation code** (`PR-11`).

A rule that exists only in code does not exist. A comment is not governance —
promote it.

## 3. The rules always in force

These apply to every task. You never need to look them up. **At most five** —
each one must be defined in `rules/` and only restated here.

| id | rule |
|---|---|
<!-- FILL: the 3–5 rules whose violation silently corrupts results. Add them to
rules/ first (amend-governance), then list them here by id. Until then this table
is intentionally empty. -->

**The dominant risk:** <!-- FILL: the failure that runs green and lies. -->

## 4. Context Discovery Protocol

Before significant work:

1. **Identify the task category** (§5).
2. **Load the minimum authoritative context required** — the entry document for
   that category, nothing else.
3. **Inspect deeper context only when the current information is insufficient.**
   Each entry document routes you to the next hop.
4. **Do not load unrelated project documentation.**
5. **When a task crosses domains, load incrementally** — follow the actual
   dependency, not the whole tree.

**Test:** if you cannot name which document authorises a claim you are about to
make, you have not loaded enough. If you loaded a document you did not cite, you
loaded too much.

## 5. Routing

### Step 1 — is this recurring work? Use the workflow.

| domain | doing | skill | status |
|---|---|---|---|
| **governance** | verified a reusable measurement — **always** | `record-observation` | observed |
| | about to change a governing file, or two of them disagree | `amend-governance` | observed |
| | changed `CLAUDE.md`, `rules/`, `docs/` or skills | `audit-governance` | observed |
| | about to create a branch, commit, PR or release | `git-workflow` *(global, strict mode)* | observed |

**`provisional` means never executed here** (`PR-08`). Use it, but treat its first
run as the observation it skipped. **Empty domains are correct** — a skill is
promoted from observed practice, never written ahead of it.

### Step 2 — identify the task category, load exactly its context

**Load the whole row, and nothing outside it.**

| task | required context |
|---|---|
| **Architectural decision** | `docs/architecture/decisions/README.md` + the ADRs it routes to |
| **Governance change** | `rules/README.md` + the `amend-governance` skill |
| **Scope question** | `docs/business/project-purpose.md` |
| **Completion** | `rules/process.md` (`PR-05`) |
<!-- FILL: one row per recurring task category, e.g.
| **New endpoint** | `docs/api/README.md` + `rules/<domain>.md` | -->

### If no category matches

**Do not fall back to reading the tree.** Load `rules/README.md`, proceed on the
rules alone, and record the missing category in `docs/open-work.md` — an
unroutable task is a gap in this table, not a licence to load everything.

### Precedence when documents conflict

**`PR-03` decides.** A conflict is itself a defect: record it, then resolve upward.
The order is not copied here.

## 6. Layout

```
CLAUDE.md                     Layer 0 — this router
rules/                        RULES — by id, one file per domain
docs/                         KNOWLEDGE
  business/                     why the project exists, its scope
  architecture/decisions/       RECORD — ADR series (ADR-###)
  open-work.md                  what is owed
records/observations.md       RECORD — the observation ledger (OBS-###)
.claude/skills/               WORKFLOWS — one directory per skill (§5)
.gitworkflow.yml              git-workflow config (strict mode)
```

## 7. Safety boundaries

**Never, without explicit human instruction** (`PR-01`, `PR-04`):

- **Delete or overwrite an irreplaceable artefact** (listed in `PR-04`).
- **Make a decision reserved to the human** (listed in `PR-01`).
- **Edit a past record.** Append-only; supersede and link (`EV-03`).
- **Relax a rule in `rules/`.** The rule changes in writing first (`PR-02`).

**Always:**

- **Record every observation** at the moment it is verified, with its count
  (`EV-01`, `EV-02`). Use `record-observation`.
- **Verify before asserting** a fact about the system or its data (`EV-04`).
- **Cite rules and records by id** in commits, documents and code comments (`PR-13`).

## 8. Before calling anything done

> Could a reader who has never seen this conversation re-check this decision from
> the recorded evidence alone — without re-deriving it, and without reading
> implementation code?

If no, it is not done (`PR-05`).
