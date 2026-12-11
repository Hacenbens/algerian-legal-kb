# M01 · I-01 — Legal document identity

**KNOWLEDGE.** Investigation I-01 of Milestone 01. The decision it supports is **ADR-006 (accepted 2026-12-11)**. Its invariants are rules `ID-01` – `ID-03` (`rules/identity.md`).

**Question:** how is a legal text identified independently of its PDFs, language editions and consolidated copies?

## 1. Evidence

| finding | evidence | consequence for identity |
|---|---|---|
| One text has several copies (JORA AR, JORA FR, MJ PDF, consolidated editions); files change after publication | OBS-007, OBS-013, OBS-015 | a file is never the identity |
| Numbered texts are cited `type n° YY-N`; the prefix matches the year of the text's date in 123 of 123 cases | OBS-021 | readable natural key; the 4-digit year comes from the date |
| The same number exists under two types: Loi 22-07 vs Décret exécutif 22-07 | OBS-021 | type is mandatory in the identity |
| Arrêtés and décisions are unnumbered (66 of 66), and (type, date) collides at least 3 times | OBS-022 | unnumbered acts need an issuer and an ordinal |
| French JORA is a declared translation of the Arabic original | OBS-023 | language versions are asymmetric |
| Arabic text does not reliably yield the reference number | OBS-024 | AR↔FR linking uses publication evidence |
| Some texts exist in one language only | OBS-003, OBS-007 | a Work may have one Expression |

## 2. The four levels

| level | is | identified by | example (dataset A) |
|---|---|---|---|
| **Work** | the legal act, independent of language and form | surrogate key + canonical URI | `/dz/law/2025/17` (Loi n° 25-17, Finance Law 2026) |
| **Expression** | the text in one language at one version date; original or translation | `{work}/{lang}@{date}` | `/dz/law/2025/17/ar@2025-12-31` (original), `/dz/law/2025/17/fr@2025-12-31` (translation of ar) |
| **Manifestation** | a published embodiment of an Expression | `{expression}/{publisher}:{locator}` | `/dz/law/2025/17/ar@2025-12-31/jora:2025-088` |
| **Item** | one stored file | `sha256:{hex}` | `sha256:e1f07400…` (FILE-0001), `sha256:c20622b6…` (FILE-0002) |

Two further entities sit beside the four levels:

- **Gazette issue** (`/dz/jora/{yyyy}/{nnn}`): a container. A Manifestation points to the issue and its pages. One issue holds many Works.
- **Compilation** (`/dz/compilation/{publisher}/{slug}/{edition}`): a consolidated edition (DGI codes). It is not a Work (`LD-05`). It is linked to the Works it consolidates.

## 3. Canonical Work URI grammar

```
numbered     /dz/{type}/{yyyy}/{n}                type = taxonomy id (registry/taxonomy.yaml)
                                                  yyyy = year of the text's own date (OBS-021); never guessed from the 2-digit prefix
                                                  n    = integer, no leading zero (22-07 → 7)
unnumbered   /dz/{type}/{yyyy-mm-dd}/{issuer}/{k}  issuer = issuing authority slug; k = ordinal of first publication (issue, page)
```

Properties:
- **Language-neutral.** Built from Latin identifiers, so the same URI applies to the AR and FR Expressions.
- **Immutable.** Never reused or re-pointed. Corrections create an alias.
- **Readable**, and a strict subset of the Akoma Ntoso components, so the `/akn/dz/act/…` form can be mapped later (ADR-006, option 4).

## 4. Worked identities

Derived mechanically by `scripts/derive_work_uri.py` over `registry/document-inventory.csv` (19 of 22 rows assigned):

| dataset | text | Work URI | Expressions available | notes |
|---|---|---|---|---|
| A | Loi n° 25-17 | `/dz/law/2025/17` | ar (original), fr | JORA 2025/088 |
| B | Ordonnance n° 75-59 (Code de commerce) | `/dz/ordinance/1975/59` | ar, fr (scanned, OBS-018) | "Code de commerce" is a title/alias of this Work. Its consolidated state at date D is an Expression produced by the amending Works (I-04) |
| B | Décret législatif n° 93-08 | `/dz/legislative_decree/1993/8` | ar, fr (scanned) | |
| B | Ordonnance n° 96-27 | `/dz/ordinance/1996/27` | ar, fr (scanned) | |
| B | Loi n° 05-02 | `/dz/law/2005/2` | ar (text layer unusable, OBS-020), fr | |
| B | Loi n° 15-20 | `/dz/law/2015/20` | ar, fr | |
| B | Loi n° 22-09 | `/dz/law/2022/9` | ar, fr | |
| — | Loi 22-07 vs Décret exécutif 22-07 | `/dz/law/2022/7` vs `/dz/executive_decree/2022/7` | — | the OBS-021 collision, resolved by type |
| — | two Arrêtés of 3 March 2022 | `/dz/ministerial_order/2022-03-03/{issuer}/{k}` | — | **not assignable yet**: issuer extraction does not exist (M03) |

**Pending (3 of 22):**
- INV-0003 (Finance Law 2025): its number has not been identified.
- INV-0017 (constitutional revision 2026): the inventory reference lacks its number.
- INV-0010 (DGI 2025 codes): still one row for 6 codes.

Each of these is "pending" by design. The script never invents an identity.

## 5. Checks

`uv run --no-project --with pytest python -m pytest -q tests/`: 6 tests, each named after the observation it pins:
- distinct Works for a shared number;
- year taken from recorded dates, never guessed;
- no leading-zero duplicates;
- unnumbered acts not keyed on (type, date);
- compilations are not Works;
- no URI conflicts in the inventory.

## 6. Open points handed to later investigations

| point | to |
|---|---|
| version-date semantics of `@{date}` (publication vs applicability) | I-03 temporal model |
| how amendments produce new Expressions of a Work (Code de commerce chain) | I-04 |
| AR↔FR linking by Gazette issue and position; `is_original` and `translation_of` | I-05 |
| issuer extraction for unnumbered acts; pre-1989 generic "décret" (2 mentions, no taxonomy type) | M03 / taxonomy review |
| MJ copies: original text or consolidated? Unknown until collected | I-06 provenance |

## 7. I-01 exit criterion

> Every inventory row has either a canonical identity or an explicit, evidence-backed reason why not, and no two rows share an identity.

**Met:** 19 assigned, 3 pending with reasons, 0 conflicts (test `test_inventory_has_no_uri_conflicts`). Binding since ADR-006 was accepted (`ID-01` – `ID-03`).
