# ADR-005 — Split the collection permission into technical access, collection authorisation and reuse permission

| | |
|---|---|
| status | **rejected** |
| date | 2026-12-11 |
| decided by | the project owner (human), in writing on 2026-12-11 (`PR-01`) |
| supersedes | — |
| superseded by | — |
| rules created | — |

## Context

An external review of the ledger (ChatGPT, 2026-12-11) pointed out that the owner's authorisation (ADR-004) covers the project's own collection,
not an institutional licence to reuse or redistribute content. DGI states "Tous droits réservés" and neither source publishes terms (OBS-014).

## Options considered

1. **Split** `collection_permission` into `technical_access`, `collection_authorisation` and `reuse_permission`, and tighten `SC-01` so collected content is not exposed outside the team until reuse is cleared.
2. **Keep the single field** with the basis recorded in ADR-004, which already names redistribution as its revisit condition.

## Decision

Rejected: keep the single `collection_permission` field (option 2).

## Consequences

`registry/sources.csv` keeps one permission column, and `SC-01` is unchanged.
The distinction between internal collection and external reuse is carried only by ADR-004's "Revisit when" clause.

## Revisit when

The project plans to expose collected content outside the research team (public dataset, external API consumers, commercial use). ADR-004 must then be revisited, and this option with it.
