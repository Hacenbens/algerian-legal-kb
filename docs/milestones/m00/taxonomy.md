# D00.02 — Legal domain taxonomy

**KNOWLEDGE.** Explains `registry/taxonomy.yaml`, which is operative (`PR-03`). This file never restates its values.

## Structure

- **9 domains / 39 subdomains.** TAX and PUB (phase A), COM (B), BNK and INV (C), then CUS, ACC, EMP and SEC (D). Phases follow ADR-003, which is *proposed*.
- **16 document types**, each mapped to exactly one of 6 **authority classes**: primary legislation, regulatory, consolidated, administrative guidance, jurisprudence and secondary (`LD-05`).
- **Gazette issue** is a container type and a first-class entity, not an attachment.

## Why authority classes

The sources mix classes: JORADP publishes enacted texts (OBS-001), DGI consolidated codes (OBS-007), and BoA regulations, instructions and notes (OBS-009).
A consolidated code can lag or differ from the Finance Law that amended it, so a consumer must always know which class it is reading.

## Classification rules

They are listed in `registry/taxonomy.yaml` under `classification_rules`. In short: one type per document, many domains per document, language editions linked but never merged (OBS-003), and machine classifications kept as machine output (`LD-03`).

## Open points (Milestone 01)

- Whether PUB stays separate from TAX or becomes a TAX subdomain. It is kept separate because the DGB and DGPP publish on budget matters beyond tax.
- Arabic labels for subdomains; only domain and document-type labels are bilingual for now.
