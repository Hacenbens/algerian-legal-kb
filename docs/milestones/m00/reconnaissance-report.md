# D00.06 — Source reconnaissance report

**KNOWLEDGE.** Results of experiments E01–E07, run on 2026-12-11 with read-only HTTP requests (curl, HEAD where possible) and a browser.
The evidence is in the ledger. This report summarises it and cites the entries; it does not replace them.
Until the owner's approval, no document content was downloaded. One sample was then collected and analysed: JORA 2025/088 FR (OBS-012, OBS-013).

| exp | source | result | evidence |
|---|---|---|---|
| E01 | JORADP | deterministic PDF URLs per language, year and issue; last file found: 2025/088 (089–091 absent) and 2026/085 on 2026-12-11, where absent means not online, not proof of non-publication (OBS-016); Arabic absent for the 1962–63 issues tested; no robots.txt; JS-driven site | OBS-001 – OBS-004 |
| E02 | DGI | 2026 codes: 6 Arabic PDFs and a ZIP of all of them; 2025: 6 PDFs; Finance Law list rendered dynamically | OBS-007, OBS-008 |
| E03 | DGB / DGPP | correct hosts are dgb.mf.gov.dz and dgpp.mf.gov.dz; the DGPP Finance Laws page redirects to the DGI list | OBS-006, OBS-008 |
| E04 | Banque d'Algérie | thematic pages with direct regulation PDFs; Law 23-09 PDF; incomplete TLS chain | OBS-005, OBS-009 |
| E05 | AAPI | cites Law 22-18 of 24 July 2022; permissive robots.txt with a sitemap | OBS-011 |
| E06 | Ministry of Justice | "Commerce et affaires", Codes and Jurisprudence sections; 7 PDFs on the home page; robots.txt returns 500 | OBS-010 |
| E07 | CNRC (Sidjilcom) | correct host is sidjilcom.cnrc.dz; formalities guide plus a downloads page | OBS-006 |

## Checklist per source (from the M00 plan)

| item | JORADP | DGI | DGB/DGPP | BoA | AAPI | MJ | CNRC |
|---|---|---|---|---|---|---|---|
| access method | ✔ | ✔ | ✔ | ✔ (browser) | ✔ | ✔ | ✔ |
| page structure | ✔ | ✔ | ✔ | ✔ | partial | ✔ | partial |
| formats | ✔ PDF | ✔ PDF/ZIP | HTML | ✔ PDF | HTML | PDF/HTML | HTML/PDF |
| languages | ✔ AR+FR | AR (2026) | — | FR seen | FR | FR+AR | EN/FR |
| publication metadata | issue/year | posting date | — | in link text | — | — | — |
| text layer or scanned | ✔ born-digital (2025/088) | **not checked** | — | **not checked** | — | **not checked** | — |
| older versions kept | ✔ back to 1962 | 2025 page kept | — | ✔ (1992 regulation) | — | — | — |
| change detection | ✔ probe `last+1` | yearly page | — | page diff | sitemap | page diff | page diff |
| collection permitted | ✔ granted (ADR-004) | ✔ granted (ADR-004) | **unestablished** | **unestablished** | **unestablished** | **unestablished** | **unestablished** |

## Not done in M00 (carried forward)

1. **Text layer or scanned** for DGI, BoA and MJ (JORADP done, OBS-013), and for older Gazette years, which may be scanned.
2. **Terms of use**: none found for JORADP or DGI (OBS-014). AAPI and the Ministry of Commerce are still to be reviewed (OBS-011).
3. **Customs (P2)** and the **Ministry of Commerce (P2)**: their structure was not inspected.
