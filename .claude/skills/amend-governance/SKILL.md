---
name: amend-governance
description: "Use before changing a governing file — CLAUDE.md, a rule in rules/, a document in docs/, or a skill — or when two of them disagree. Classifies the change and finds what allows it before anything is edited. The right outcome is sometimes an observation, an ADR, or no change at all."
---

# amend-governance

| | |
|---|---|
| **domain** | governance |
| **status** | observed — ported from formation-scout; its first run here corrects it |
| **owns** | the **authority** step of the governance loop (`PR-12`) |

**The mistake this prevents:** finding a contradiction and fixing the nearest file
straight away.

## TRIGGER

About to change `CLAUDE.md`, a rule, a `docs/` document, a skill, the routing or
the precedence — or two of them disagree.
**Not for:** recording a measurement (`record-observation`), ordinary code changes.

## INPUT

A proposed change written as *Now:* / *Proposed:*, or two contradicting documents.
Load only the files the change touches.

## WORKFLOW

1. **Write *Now:* and *Proposed:*.** If you cannot write both, do not edit.
2. **Classify** — what kind of change is this?

| it is… | outcome |
|---|---|
| only a finding | `record-observation` — **stop here** |
| a choice no measurement settles | write an ADR — **stop here** unless it creates a rule |
| nothing actually wrong | no change; write down why — **stop here** |
| a rule change | edit `rules/` first (`PR-02`), then what it governs |
| a knowledge / workflow / routing / structure change | edit that one kind only (`PR-07`) |

3. **Find what allows it**: an `OBS-###`, an `ADR-###`, a higher rule (`PR-03`), or
   an explicit human instruction. **If nothing does, stop and ask** (`PR-01`).
   Never write a record to justify a change already decided.
4. **List every file it touches, and why.** Past records never change (`EV-03`).
5. **Make the smallest change.** Keep ids, cite never copy, keep each file its kind.
   `CLAUDE.md` stays a router (`PR-09`).
6. **Write the change summary** in the conversation: Now / Proposed / kind /
   authority / files / impact. It becomes the governance commit body.
7. **Run `audit-governance`.**

## OUTPUT

The changed files (only those listed in step 4) and a change summary — or a
written reason for no change.

## DONE CONDITION

- [ ] Now / Proposed written before any edit
- [ ] kind decided; authority named; evidence or ADR linked
- [ ] checked against higher documents (`PR-03`)
- [ ] past records untouched
- [ ] `audit-governance` passed → commit with `git-workflow` strict, type `governance`

**Stop and ask the human if** nothing allows it, it clashes with a higher
document, it would rewrite a record, it relaxes a rule, or you cannot tell what
kind of document it is.
