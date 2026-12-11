# ADR-004 — Grant automated collection from JORADP and DGI

| | |
|---|---|
| status | accepted |
| date | 2026-12-11 |
| decided by | the project owner (human), in writing in the working session of 2026-12-11 (`PR-01`, `SC-01`) |
| supersedes | — |
| superseded by | — |
| rules created | — |

## Context

`SC-01` forbids automated collection until a human sets `collection_permission` for the source.
Neither JORADP nor DGI publishes terms of use. JORADP has no robots.txt, and DGI's footer states "Tous droits réservés" (OBS-004, OBS-014).
No measurement can settle whether to collect. It is a risk decision for the owner.

## Options considered

1. **Grant now, for the two P0 sources.** Unblocks M02 for the fiscal pilot. The owner bears the risk of collecting without published terms.
2. **Ask the SGG and DGI first.** The cleanest legal basis, but it blocks M02 for an unknown time.
3. **Manual collection only.** No automated-reuse question arises, but it contradicts the hybrid pipeline (ADR-002).

## Decision

Set `collection_permission = granted` for **JORADP** and **DGI** only. All other sources stay `unestablished`.

## Consequences

- M02 connectors may target JORADP (issue enumeration, OBS-001) and DGI.
- Collection must stay polite (low request rate, an identifying user agent). The rate is set in M02.
- `SC-02` and `SC-03` still apply in full.
- The basis is the owner's decision, not published terms (OBS-014). This is recorded so it can be revisited.

## Revisit when

Either institution publishes terms of use or answers a request, objects to the collection, or the project's use moves from internal research to redistribution.
