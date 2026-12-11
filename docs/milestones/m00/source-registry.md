# D00.03 — Institutional source registry

**KNOWLEDGE.** Explains `registry/sources.csv` (operative, `PR-03`): 10 sources, 2 at P0, 6 at P1 and 2 at P2.

## Field definitions

| field | meaning |
|---|---|
| `source_type` | the authority class the source mainly publishes (`registry/taxonomy.yaml`) |
| `discovery_method` | how new documents are detected, **as observed** (OBS-001, OBS-007, OBS-009) |
| `reliability_level` | authoritative (enacted text of record) · official-regulatory · official-consolidated · official-secondary |
| `priority` | P0 core pilot · P1 first expansion · P2 later |
| `automation_status` | manual · semi-automated · automated. All are `manual` until M02 |
| `collection_permission` | `unestablished` · `granted` · `refused`, set by a human (`SC-01`) |
| `tls_ok` | whether a standard TLS client verifies the host (OBS-005); `no` means an intermediate must be pinned (`SC-02`) |
| `evidence` | the OBS entries that back the row |

## Key findings

1. **JORADP is the backbone and the easiest to collect**: the PDF URLs can be computed per issue and language (OBS-001), and new issues are detected by probing `last + 1` (OBS-002). It has no robots.txt (OBS-004), so permission must be obtained explicitly.
2. **Finance Laws are better collected from JORADP than from DGI/DGPP**, whose listing is dynamic (OBS-008).
3. **DGI offers consolidated tax codes, in Arabic only for 2026** on the page inspected (OBS-007). They are valuable for comparison, but they are not the enacted text.
4. **BoA and Customs need certificate-chain handling** (OBS-005).
5. **Two hostnames from the planning notes were wrong** and have been corrected (OBS-006).
