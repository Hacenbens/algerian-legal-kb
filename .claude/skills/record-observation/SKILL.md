---
name: record-observation
description: "Use when a verified measurement produces evidence that future reasoning, governance or implementation may rely on — a count, a rate, a cardinality, a defect, an environment behaviour. Appends a well-formed entry to records/observations.md. Required by EV-01. Not for execution facts: a command completing or a file existing is not an observation."
---

# record-observation

| | |
|---|---|
| **domain** | governance |
| **status** | observed — ported from formation-scout; its first run here corrects it |
| **owns** | the **evidence** step of the governance loop (`PR-12`) |

## TRIGGER

A verified measurement that future work may rely on (`EV-01`). Relevance is the
test, not size.

| not an entry | goes instead |
|---|---|
| an execution fact ("the build passed") | the conversation |
| a bare inference | the *Implication* of the measurement it came from |
| a choice with no measurement | an ADR (`PR-07`) |

A measurement whose decision is not yet taken **is** an entry — status `open`.

## INPUT

A measurement with a **count**, a **method** anyone can re-run, and what it was
measured on (`EV-02`). Not verified yet → verify first (`EV-04`).
This skill **never changes a governing file** (`PR-12`).

## WORKFLOW

1. **Next id**: `grep -oE '^### OBS-[0-9]{3}' records/observations.md | tail -1` → increment. Never reuse.
2. **Supersedes / resolves?** `grep -n '<keyword>' records/observations.md`. Never edit the earlier entry (`EV-03`).
3. **Fill** [templates/observation-entry.md](templates/observation-entry.md) — every required field.
4. **Append** at the end of the ledger. Never insert above.
5. **Propagate**:

| the finding… | also |
|---|---|
| contradicts a rule | run `amend-governance` — never edit the rule here |
| is settled and general | promote into the relevant `docs/` file, citing the id |
| is open work | add it to `docs/open-work.md` |
| resolves an open entry | remove that entry from `docs/open-work.md` |

## OUTPUT

One new entry at the end of the ledger; the propagations step 5 requires.

## DONE CONDITION

- [ ] id defined exactly once, next in sequence
- [ ] count, method, source/snapshot present (`EV-02`)
- [ ] decision or `open` status present
- [ ] no past entry edited (`EV-03`)
- [ ] propagations made
