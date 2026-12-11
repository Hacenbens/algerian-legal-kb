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

**algerian-legal-kb** answers this question: *what does Algerian financial, commercial and business law say on a point, in which official text and version, and how has it changed?*
The answers come from a traceable, bilingual (AR/FR), version-aware knowledge base served by an API to a research team and to AI applications (ADR-002).
**Status:** Milestone 00 (research and scope) is in review; see `docs/milestones/m00/README.md`. No pipeline code exists yet.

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
| `LD-01` | every published record traces to an official publication (source, issue or URL, page, file hash, extraction run) |
| `LD-02` | historical states are never overwritten; changes create versions or relationships |
| `LD-03` | original legal text is never rewritten by a machine; machine output is a separate field |
| `LD-04` | legal status (in force, repealed, dates) is never asserted without a recorded source; otherwise `unknown` |
| `SC-02` | TLS verification is never disabled; pin the missing intermediate instead |

**The dominant risk:** serving the **wrong version** of a provision, or calling it in force when that is unproven. The pipeline runs green and the answer looks authoritative (`LD-04`).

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
| **Milestone work / acceptance** | `docs/project-plan.md` + `docs/milestones/<mNN>/README.md` |
| **Adding or changing a source** | `registry/sources.csv` + `docs/milestones/m00/source-registry.md` + `rules/collection.md` |
| **Inventory / classification** | `registry/document-inventory.csv` + `registry/taxonomy.yaml` + `rules/legal-data.md` (`LD-05`) |
| **Collector / connector code** | `rules/collection.md` + the source's OBS entries |
| **Data model, versioning, API output** | `rules/legal-data.md` + `docs/milestones/m00/requirements.md` + `docs/milestones/m01/README.md` |
| **Identity, URIs, references** | `docs/milestones/m01/i01-document-identity.md` + ADR-006 + `scripts/derive_work_uri.py` |
| **Running the checks** | `uv run --no-project --with pytest python -m pytest -q tests/` + the `audit-governance` skill |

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
\1  project-plan.md               milestones M00–M08 and their acceptance criteria
  milestones/m00/               Milestone 00 deliverables
  business/                     why the project exists, its scope
  architecture/decisions/       RECORD — ADR series (ADR-###)
  open-work.md                  what is owed
registry/                     machine-readable taxonomy, source registry, inventory, collected-file manifest (operative, PR-03)
scripts/                      implementation (currently: Work URI derivation)
tests/                        pytest; test names cite the OBS id they pin (PR-13)
data/originals/               collected original files, git-ignored; provenance in registry/collected-files.csv
\1 — the observation ledger (OBS-###)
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
