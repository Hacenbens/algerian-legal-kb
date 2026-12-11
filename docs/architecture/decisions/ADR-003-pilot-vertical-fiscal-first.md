# ADR-003 — Build the first vertical slice on fiscal legislation before commercial, banking and investment

| | |
|---|---|
| status | accepted |
| decided by | the project owner (human), in writing on 2026-12-11 (`PR-01`) |
| date | 2026-12-11 |
| supersedes | — |
| superseded by | — |
| rules created | — |

## Context

ADR-002 fixes a wide scope (8 domains). Ingesting all of it at once would delay the first end-to-end, testable pipeline.
The planning conversation recommended an order. The owner accepted it on 2026-12-11.

## Options considered

1. **Fiscal first (Phase A), then commercial (B), banking and investment (C), then others (D).** Finance Laws recur every year, are well defined, and are published both in the Gazette (OBS-001) and as consolidated DGI codes (OBS-007), so the slice exercises primary-versus-consolidated reconciliation early.
2. **Banking first.** BoA exposes clean thematic PDF listings (OBS-009), which makes collection easy. The corpus is smaller and has fewer amendment chains, so it is a weaker test of versioning.
3. **All P0 sources in breadth.** Fastest coverage, but no single domain gets validated end to end.

## Decision

Build the first vertical slice on fiscal legislation: Finance Laws 2025 and 2026 from JORADP, plus the DGI 2025 and 2026 codes.

## Consequences

Inventory priorities (`registry/document-inventory.csv`, column `phase`) follow this order. Phase B (commercial) already has a test set: the Code de commerce and its amendment chain (OBS-015).

## Revisit when

The owner rejects it, or the JORADP feasibility question (OBS-004) blocks Gazette collection.
