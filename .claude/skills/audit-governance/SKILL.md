---
name: audit-governance
description: "Use after changing CLAUDE.md, a rule, a governing document, a skill, routing or precedence — or to check whether the governing system is still sound. Runs mechanical checks and lists judgement items. It reports defects; it never repairs them."
---

# audit-governance

| | |
|---|---|
| **domain** | governance |
| **status** | observed — ported from formation-scout; its first run here corrects it |
| **owns** | the **coherence** step of the governance loop (`PR-12`) |

> **Does the repository still hold one coherent system of authority, or has the
> change introduced drift?**

**The audit reports. It never repairs** (`PR-12`). Defects go to
`amend-governance`.

## TRIGGER

After changing `CLAUDE.md`, `rules/`, `docs/`, `.claude/skills/`, routing or
precedence. Also as `audit_cmd` in `.gitworkflow.yml`, so every `governance`
commit runs it.

## INPUT

The working tree (staged changes included).

## WORKFLOW

1. `python3 .claude/skills/audit-governance/scripts/checks.py`
2. Read every **FAIL** — each is a defect.
3. Read every **REVIEW** list — judgement, not verdicts. Decide which are real.
4. Judgement checks the script cannot do:
   - does each citation name the rule the statement actually relies on? (`PR-07`)
   - does `CLAUDE.md` still route rather than summarise? (`PR-09`)
   - does any `docs/` file state a rule with no id? (`PR-07`)
5. Report the verdict and, per defect, the workflow that repairs it.

## OUTPUT

A verdict — `PASS`, `PASS WITH KNOWN GAPS` (only REVIEW items remain, each named),
or `FAIL` — and the defect list. **No file changed.**

## DONE CONDITION

- [ ] script run; exit code reported
- [ ] every REVIEW item read and classified
- [ ] the four judgement checks done
- [ ] no repair made during the audit
