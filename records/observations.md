# Observation ledger

**RECORD.** Append-only record of every verified measurement about this project's
system, data or environment: what was seen, the evidence, the decision it drove,
and its status (`EV-01`, `EV-02`, `EV-03`).

**How to use it.** Add an entry with the `record-observation` skill the moment
something is verified. Cite entries by id (`OBS-###`) in commits, rules and docs.
When an entry is later contradicted, **do not edit it** — append a superseding
entry and link back.

Status: `acted` implemented · `open` decision still needed · `blocked` external

---

<!-- Entries below, oldest first. Format: .claude/skills/record-observation/templates/observation-entry.md -->

---

### OBS-001 — JORADP Gazette PDFs follow a deterministic URL per language, year and issue

**Type:** environment

**Claim:**
Official Gazette issues are served as PDFs at
`https://www.joradp.dz/FTP/JO-FRANCAIS/{YYYY}/F{YYYY}{NNN}.pdf` (French) and
`https://www.joradp.dz/FTP/jo-arabe/{YYYY}/A{YYYY}{NNN}.pdf` (Arabic), where NNN is the
zero-padded issue number.

**Scope:**
www.joradp.dz Gazette archive (issues listed under Measurement).

**Measurement:**
10 of 10 French probes (2025/088, 1990/001, 2026/001, 050, 080, 085, 1962–1965/001) and 9 of 9 Arabic probes for
issues 1964 or later (2025/088, 2026/001, 050, 080, 085, 1964–1965/001, 002) returned `200` (2025/088 checked as `application/pdf`);
2025/088 is 430,583 B (FR) and 745,949 B (AR). The path fragments `FTP/jo-francais/` and
`FTP/jo-arabe/` also appear in the site's own `/JVS/Journal.js`.

**Method:**
`curl -sS -I -L -A Mozilla/5.0 https://www.joradp.dz/FTP/JO-FRANCAIS/2025/F2025088.pdf` (same for each issue);
`curl -sS https://www.joradp.dz/JVS/Journal.js | grep -oiE 'FTP[^"\x27 ;]*'`

**Source / snapshot:**
www.joradp.dz, probed 2026-12-11.

**Implication:**
Gazette discovery can be done by issue enumeration; no HTML scraping is required for E01.

**Decision:**
Adopt issue enumeration as the JORADP discovery method in the source registry (D00.03).

**Status:** acted

---

### OBS-002 — Gazette issue counts: 88 issues in 2025, 85 published in 2026 so far

**Type:** environment

**Claim:**
Issue 088 is the last 2025 issue present at the OBS-001 URL pattern, and issue 085 is the latest 2026 issue present on 2026-12-11.

**Scope:**
JORADP 2025 and 2026, both languages.

**Measurement:**
2025: 088 → 200 (FR, AR); 089, 090, 091 → 404 (FR, AR): 6 of 6 absent.
2026: 085 → 200 (FR, AR); 086 → 404 (FR), found by binary search over 85–120.

**Method:**
HEAD requests as in OBS-001; binary search on the FR 2026 issue number, then a check that the AR file exists for the result.

**Source / snapshot:**
www.joradp.dz, 2026-12-11.

**Implication:**
New-issue monitoring = probe `last_known + 1` per language. The planning conversation's claim that Law 25-17 (Finance Law 2026)
is in issue 88 of 31 Dec 2025 is *consistent* with 088 being the year's last issue, but the issue's content was **not** checked.

**Decision:**
Inventory row for Law 25-17 keeps `verification = unverified-claim` until the PDF is read.

**Status:** open

---

### OBS-003 — Arabic Gazette PDFs are absent at the URL pattern for 1962–1963 issues tested

**Type:** data

**Claim:**
For 1962 and 1963, the Arabic URL pattern returns 404 for the issues tested, while the French PDFs exist; from 1964 both exist.

**Scope:**
Issues 001 and 002 of 1962–1965 (Arabic), issue 001 (French).

**Measurement:**
AR: 1962/001, 1962/002, 1963/001, 1963/002 → 4 of 4 `404`; 1964/001, 1964/002, 1965/001, 1965/002 → 4 of 4 `200`.
FR 001 for 1962–1965 → 4 of 4 `200`.

**Method:**
HEAD requests as in OBS-001.

**Source / snapshot:**
www.joradp.dz, 2026-12-11.

**Implication:**
Bilingual pairing cannot be assumed for all years; a document may have only one language manifestation in the archive.
Why the Arabic files are missing (not published, not digitised or published elsewhere) is **not** established.

**Decision:**
The data model must allow a legal document with one language manifestation (input to Milestone 01).

**Status:** open

---

### OBS-004 — JORADP publishes no robots.txt and exposes no Gazette PDF links in static HTML

**Type:** environment

**Claim:**
`/robots.txt` is not found, and the home and SGG pages are JavaScript-driven, with no direct Gazette PDF `href`s.

**Scope:**
`/robots.txt`, `/HFR/Accueil.htm`, `/hfr/Sgg.htm`.

**Measurement:**
robots.txt → 404. `href="….pdf"` count: Accueil 0 and Sgg 0; Sgg contains only 2 `/TRV/*.pdf` strings (F2004B03, F2024B01).

**Method:**
`curl -sS -o robots.txt -w '%{http_code}' https://www.joradp.dz/robots.txt`; `grep -oiE 'href="[^"]+\.pdf"'` on the saved pages.

**Source / snapshot:**
www.joradp.dz, 2026-12-11.

**Implication:**
There is no machine-readable crawl policy, so permission to collect must come from terms of use or the institution.

**Decision:**
Legal feasibility of bulk collection from JORADP stays unestablished; it is a human decision.

**Status:** open

---

### OBS-005 — Two institutional hosts serve incomplete TLS certificate chains

**Type:** environment

**Claim:**
www.bank-of-algeria.dz and www.douane.gov.dz do not send the intermediate certificate, so a standard client such as curl/OpenSSL fails verification.

**Scope:**
The 11 hosts probed during Milestone 00 reconnaissance.

**Measurement:**
2 of 11 hosts fail with `Verify return code: 21 (unable to verify the first certificate)`.
BoA leaf issuer: DigiCert Global G2 TLS RSA SHA256 2020 CA1. Customs leaf issuer: Sectigo Public Server Authentication CA DV R36.
Both pages load in a browser, which fetches the missing intermediate itself.

**Method:**
`curl -sS -L https://www.bank-of-algeria.dz/`; `echo | openssl s_client -connect www.bank-of-algeria.dz:443 -servername www.bank-of-algeria.dz`

**Source / snapshot:**
2026-12-11.

**Implication:**
Connectors for these sources need the issuer's intermediate CA added to their trust bundle. Disabling verification would let a
tampered document enter the evidence chain.

**Decision:**
Never disable certificate verification. Supply the missing intermediate instead (to be made a rule).

**Status:** acted

---

### OBS-006 — Two hostnames in the planning conversation do not resolve; the institutions' working hosts were identified

**Type:** environment

**Claim:**
`www.dgb.gov.dz` and `www.cnrc.dz` / `cnrc.dz` do not resolve. The working hosts are `dgb.mf.gov.dz`, `dgpp.mf.gov.dz` and `sidjilcom.cnrc.dz`.

**Scope:**
DGB and CNRC entries of the source registry.

**Measurement:**
3 of 3 names do not resolve (curl error 6 / empty `getent`). 3 of 3 alternatives resolve, and their pages return 200.

**Method:**
`getent hosts <name>`; `curl -sS -L -o /dev/null -w '%{http_code}' <url>`

**Source / snapshot:**
2026-12-11.

**Decision:**
The source registry uses the resolving hosts.

**Status:** acted

---

### OBS-007 — DGI publishes the 2026 tax codes as 6 Arabic PDFs plus a "download all" ZIP

**Type:** data

**Claim:**
The DGI 2026 tax codes page lists 6 codes, all Arabic editions (`_2026_ar`), and a category download that returns `2026.zip`.
The 2025 page lists 6 PDFs with their sizes.

**Scope:**
`/about-us-ar/actu-ar/codes-fiscaux-ar` (2026) and `/about-us-ar/actu-ar/codesefiscaux-2025` (2025) on www.mfdgi.gov.dz.

**Measurement:**
2026: 6 of 6 entries are `_ar`: Impôts Directs et Taxes Assimilées, Taxes sur le chiffre d'affaires, Procédures Fiscales,
Impôts Indirects, Enregistrement, Timbre. The page says it was posted on 07 May 2026. The ZIP endpoint gives `200 application/octet-stream`,
`Content-Disposition: attachment; filename="2026.zip"`. 2025: 6 "Format: PDF" entries (for example Enregistrement 2.35 MB, TCA 2.85 MB, Timbre 2.29 MB, IDTA 3.99 MB).

**Method:**
Saved the pages with curl; extracted `[…]_2026_(ar|fr)` tokens and "Format: PDF" occurrences from the text; HEAD on
`index.php?option=com_dropfiles&task=frontfile.downloadCategory&cate_id=802&cate_name=2026`.

**Source / snapshot:**
www.mfdgi.gov.dz, 2026-12-11.

**Implication:**
French editions of the 2026 codes were not found on this page. Whether they exist elsewhere is **not** established.

**Decision:**
Inventory the 6 Arabic 2026 codes as consolidated codes (not primary legislation).

**Status:** acted

---

### OBS-008 — The Finance Law listing is rendered dynamically; DGPP links to DGI for it

**Type:** environment

**Claim:**
DGPP's "Finance Laws" page states that the laws are available at a DGI link. The DGI list (`loi-des-finances?view=frontlist&catid[0]=533`)
contains no Finance Law titles in its static HTML.

**Scope:**
dgpp.mf.gov.dz/en/finance-laws/ and the DGI Finance Law list.

**Measurement:**
0 matches for `loi de finances … 20YY` titles in the 1,173-line DGI response (only the menu label "Loi de Finances 2026"); 5 + 9 `com_dropfiles` tokens and 2 `AJAX` tokens.
DGPP page: 0 `.pdf` hrefs.

**Method:**
`curl -g` the listing URL; regex search of the de-tagged text.

**Source / snapshot:**
2026-12-11.

**Implication:**
Collecting Finance Laws from DGI needs either a browser-rendered fetch or the Dropfiles endpoint. JORADP (OBS-001) is the simpler and more authoritative path.

**Decision:**
Finance Laws are collected from JORADP; DGI/DGPP are secondary (P1) for them.

**Status:** acted

---

### OBS-009 — Banque d'Algérie lists regulations as direct PDF links on thematic pages

**Type:** environment

**Claim:**
The regulatory framework is organised in thematic pages that link regulation PDFs under `/stoodroa/{YYYY}/{MM}/`. Law 23-09 is at `/stoodroa/2023/08/loi.pdf`.

**Scope:**
`/cadre-legislatif-et-reglementaire/` and `/centrale-reglement/`, read through the browser (see OBS-005).

**Measurement:**
`/centrale-reglement/`: 7 PDF links, including Règlements 2012-01, 2011-07, 2008-01, 96-07 and 92-03.
`/cadre-legislatif-et-reglementaire/`: 223 links, 1 PDF (Law 23-09, "du 21 juin 2023" in the link text), plus links to thematic regulation pages,
"Les Instructions" and "Les notes aux banques".

**Method:**
Chrome on 2026-12-11: `document.querySelectorAll('a[href]')` filtered on `.pdf`.

**Source / snapshot:**
www.bank-of-algeria.dz, 2026-12-11.

**Decision:**
Register BoA as a regulatory source with discovery by thematic page listing; regulation, instruction and note are separate document types.

**Status:** acted

---

### OBS-010 — Ministry of Justice portal: a "Commerce et affaires" section, 7 PDF links on the home page, robots.txt errors

**Type:** environment

**Claim:**
droit.mjustice.dz redirects to droit.mjustice.gov.dz. The French home page has sections for Constitution, Codes, Conventions, Jurisprudence (Cour suprême, Conseil d'État)
and "Commerce et affaires", and links 7 PDFs. robots.txt does not answer normally.

**Measurement:**
7 `.pdf` mentions on `/fr/`, including `/sites/default/files/revision_Constitution_jo_22_2026_fr.pdf`, `ACivil.pdf` and `code_famille.pdf`.
`/robots.txt` → 301 on the old host, then `500 Internal Server Error` on the .gov host.

**Method:**
curl of `/fr/` and `/robots.txt`; grep of the PDF hrefs; text search for the section labels.

**Source / snapshot:**
2026-12-11.

**Decision:**
Register as a P1 consolidated/secondary source for commercial law.

**Status:** acted

---

### OBS-011 — robots.txt of AAPI, DGI and the Ministry of Commerce do not disallow content paths

**Type:** environment

**Claim:**
AAPI disallows only `/wp-admin/` and one plugin JSON file. DGI disallows only Joomla system directories. The Ministry of Commerce disallows nothing.

**Measurement:**
3 of 3 robots.txt files returned 200. 0 disallow rules on content paths.
AAPI declares a sitemap: `https://aapi.dz/wp-sitemap.xml`. The AAPI page cites "loi n° 22-18 relative à l'investissement du 24 juillet 2022" (3 mentions of 22-18).

**Method:**
`curl https://<host>/robots.txt`; grep of `User-agent|Disallow|Sitemap`.

**Source / snapshot:**
2026-12-11.

**Implication:**
robots.txt is a technical permission, not a reuse licence. The terms of use were not reviewed.

**Decision:**
none yet. The terms-of-use review is open work.

**Status:** open

---

### OBS-012 — JORA 2025/088 (FR) contains only Law 25-17 of 14 Dec 2025, the Finance Law for 2026

**Type:** data

**Claim:**
French Gazette issue 88 of 2025 is dated 31 December 2025 (11 Rajab 1447). Its table of contents lists one text: "Loi n° 25-17 du 23 Joumada Ethania 1447
correspondant au 14 décembre 2025 portant loi de finances pour 2026". The law is signed "Fait à Alger, le … 14 décembre 2025".

**Scope:**
`data/originals/joradp/2025/F2025088.pdf`, SHA-256 `e1f074005b7b3504029f06e972dd1f2550f2f1bf1fdc845dc7bfaaf81e977be2`.

**Measurement:**
1 of 1 entries in the SOMMAIRE (page 2) is Law 25-17. The signature date (14 Dec 2025) differs from the issue date (31 Dec 2025): 2 distinct dates for one text.

**Method:**
`pdftotext -layout F2025088.pdf - | head -60`; `grep -n "25-17\|Fait à Alger"` on the extracted text.

**Source / snapshot:**
https://www.joradp.dz/FTP/JO-FRANCAIS/2025/F2025088.pdf, retrieved 2026-12-11T16:24:38Z (owner-approved download).

**Implication:**
Enactment (signature) date and publication date must be separate fields, as `LD-04` already requires. The planning conversation's claim is confirmed.

**Decision:**
INV-0001 and INV-0002 set to `content-verified`; INV-0002 dates filled in (enacted 2025-12-14, published 2025-12-31).

**Status:** acted

**Resolves:** OBS-002 — the claim it left unverified is now verified.

---

### OBS-013 — The 2025/088 PDF is born-digital; naive "Art. N" detection mixes the law's own articles with quoted articles of amended codes

**Type:** data

**Claim:**
The file has a full text layer: it was produced with QuarkXPress 20 and Acrobat Distiller, with 5 embedded Type 1C fonts, so no OCR is needed.
The law has 176 own articles ("Article 1er" plus "Art. 2" to "Art. 176"). Line-start article headings also match articles quoted from the codes being amended.

**Scope:**
Same file as OBS-012 (94 pages, PDF 1.6, not encrypted).

**Measurement:**
- Text per page: 1 of 94 pages has fewer than 200 non-space characters (page 2, the table of contents, 170 characters). The extracted text is 397,889 bytes and 40,038 words.
- Line-start `Art. N`: 208 lines, 184 unique labels, maximum number 403. 139 further lines start with `« Art. N` (quoted).
- Strict pattern `^Art. N. —`: 177 matches. 175 form the sequence 2…176. 2 are quoted code articles (378, 379, inserted by Art. 64 into the code des impôts indirects without a leading «).
- 351 occurrences of "sans changement", the partial-amendment notation ("… (sans changement jusqu'à) …").
- PDF CreationDate 2026-01-04 13:56 CET; HTTP Last-Modified 2026-01-04 12:56:50 GMT, which is 4 days after the issue date.

**Method:**
`pdfinfo`, `pdffonts`; `pdftotext -f p -l p` per page; `grep -cE '^\s*Art\. ?[0-9]+'`, `grep -cE '^\s*«\s*Art\.'`, and a sequence check on `^Art\. ?[0-9]+\.? ?—` with awk; `grep -c "sans changement"`.

**Source / snapshot:**
As OBS-012.

**Implication:**
(1) M03 article segmentation needs quote-block awareness (a quoted block's later lines carry no «), not a line regex.
(2) Finance Law amendments are partial ("sans changement jusqu'à"), so an amended article's new text cannot be reconstructed from the amending law alone. The base text is needed. This is an input to the M01 versioning model.
(3) The served file was produced after publication, so files can change after the issue date. This supports `SC-03`.

**Decision:**
none yet. These are inputs to M01 (versioning) and M03 (segmentation).

**Status:** open

---

### OBS-014 — Neither JORADP nor DGI publishes terms of use; DGI states "Tous droits réservés"

**Type:** environment

**Claim:**
No terms-of-use or legal-notice link was found on the JORADP or DGI pages inspected. The DGI footer reads "© Copyright {2024}, Tous droits réservés, Développé par la Direction Générale des Impôts".
The SGG page lists among its services "la reproduction et la commercialisation des CD ROM élaborés par le service informatique du Secrétariat Général".

**Scope:**
JORADP `/HFR/Accueil.htm` and `/hfr/Sgg.htm`; DGI `codes-fiscaux-ar` and the Finance Law list page.

**Measurement:**
0 of 4 pages have a link whose text or URL matches `mention|condition|légal|utilisation|confidential|شروط|قانوني` (the only match is DGI's "دفاتر الشروط", meaning tender specifications, which is unrelated).
2 of 2 DGI pages carry the "Tous droits réservés" footer. JORADP robots.txt is absent (OBS-004).

**Method:**
Regex over the `<a>` elements and the © text of the saved pages (recon of 2026-12-11).

**Source / snapshot:**
2026-12-11.

**Implication:**
The permission to collect cannot be derived from published terms. It rests on the owner's decision.

**Decision:**
The owner granted automated collection from JORADP and DGI on 2026-12-11, in writing in the session.

**Status:** acted

**Resolves:** OBS-004 — the collection-permission question for JORADP is decided by the owner.

---

### OBS-015 — The Code de commerce is Ordonnance 75-59 (JO 1975/101), amended by 5 texts listed on the MJ portal

**Type:** data

**Claim:**
The Ministry of Justice page "Principaux textes législatifs et réglementaires nationaux relatifs au commerce et aux affaires" lists
"Ordonnance n° 75-59 du 26 septembre 1975 portant code de commerce (Journal officiel n° 101, année 1975)". It says the ordinance was "Modifiée et complétée par"
5 texts, each with its Gazette issue, and links a French PDF for each. The JORADP Gazette 1975/101 exists in both languages.

**Scope:**
The Code de commerce entry of that MJ page; JORADP 1975/101.

**Measurement:**
6 texts in the entry: 75-59 (JO 101/1975), décret législatif 93-08 (JO 27/1993), ordonnance 96-27 (JO 77/1996), loi 05-02 (JO 11/2005),
loi 15-20 (JO 71/2015), loi 22-09 (JO 32/2022). JORADP 1975/101: FR `200 application/pdf` 6,164,541 B; AR `200 application/pdf` 4,276,768 B.

**Method:**
`curl` of `https://droit.mjustice.gov.dz/fr/content/principaux-textes-l%C3%A9gislatifs-et-r%C3%A9glementaires-nationaux-relatifs-au-commerce-et-aux-affaires`.
Regex `(Décret législatif|Ordonnance|Loi) n° N-N … (Journal officiel n° N, année N)` over the de-tagged block from "Ordonnance n° 75-59" to the next "•".
HEAD on `FTP/JO-FRANCAIS/1975/F1975101.pdf` and `FTP/jo-arabe/1975/A1975101.pdf`.

**Source / snapshot:**
droit.mjustice.gov.dz and www.joradp.dz, 2026-12-11.

**Implication:**
The MJ list is a secondary compilation. Whether these 5 are **all** the amendments is not established. The Gazette references allow each one to be collected from JORADP (OBS-001).

**Decision:**
INV-0011 becomes url-verified with its Gazette issue, and the 5 amending texts are added to the inventory as a COM amendment-chain test set.

**Status:** acted

---

### OBS-016 — A 404 at the Gazette URL pattern shows the file is absent, not that the issue was never published

**Type:** data

**Claim:**
OBS-002's title ("88 issues in 2025, 85 published in 2026") states more than its measurement shows. The probes show only that the files for 2025/089–091
and 2026/086 are absent at the OBS-001 pattern on 2026-12-11. A 404 can also mean an archive gap, a late upload or a different file name.

**Scope:**
How JORADP 404 responses are interpreted (OBS-002, OBS-003).

**Measurement:**
The evidence for "088 is the last 2025 issue": 3 of 3 consecutive higher numbers absent (089–091), and the 088 issue date is 31 Dec 2025 (OBS-012).
This is consistent with 088 being the last issue, but it does not prove it. No probe distinguishes "not published" from "not online".

**Method:**
Re-reading of the OBS-002 and OBS-012 evidence; no new requests.

**Source / snapshot:**
OBS-002, OBS-012; external review of the ledger, 2026-12-11.

**Implication:**
Connectors must record *discovery status* (found, absent at the URL, error) separately from *publication status*, and must never infer non-publication from a 404.
The same applies to the Arabic gaps in OBS-003.

**Decision:**
Knowledge documents restate the 2025/2026 counts as "last file found" rather than "issues published". The discovery-versus-publication distinction is an M02 input.

**Status:** acted

**Supersedes:** OBS-002 — the measurement stands; the title's "88 issues" and "85 published" overstate it.

---

### OBS-017 — 13 Gazette PDFs collected for the M01 test datasets; one first attempt was truncated and discarded

**Type:** environment

**Claim:**
All 13 owner-approved files (AR 2025/088, and FR + AR for 1975/101, 1993/027, 1996/077, 2005/011, 2015/071, 2022/032) are stored complete.
The first download of A1975101 timed out partway; that partial file was deleted and fetched again.

**Scope:**
`data/originals/joradp/{1975,1993,1996,2005,2015,2022,2025}/`, listed in `registry/collected-files.csv` (FILE-0002 – FILE-0014).

**Measurement:**
14 of 14 files on disk (13 new plus F2025088) have a size equal to their HTTP `Content-Length`. 14 of 14 pass `qpdf --check`.
2 of 14 (F2025088, A2025088) pass with warnings: linearization hint-table mismatches only, no structural error.
The first A1975101 attempt received 3,453,353 of 4,276,768 B (curl timeout after 180 s); the second received 4,276,768 B.

**Method:**
`curl -D headers -o file` per URL (OBS-001 pattern), 2 s apart; `stat -c%s` compared with `Content-Length`; `sha256sum`; `qpdf --check`.

**Source / snapshot:**
www.joradp.dz, 2026-12-11 (permission: ADR-004).

**Implication:**
HTTP 200 alone does not prove a complete file. A connector must compare the received size with `Content-Length` and reject partial files (`SC-03`).

**Decision:**
The manifest records size and SHA-256 for each file. A size check is an M02 connector requirement.

**Status:** acted

---

### OBS-018 — Gazette issues from 1975–1996 are scanned images without a text layer; 2005 onward are born-digital

**Type:** data

**Claim:**
The 6 files for 1975/101, 1993/027 and 1996/077 (FR and AR) are image scans with no fonts and no extractable text. The 8 files from 2005 onward carry embedded fonts and a text layer.

**Scope:**
The 14 collected Gazette PDFs.

**Measurement:**
Scanned: 6 of 6 files from 1996 or earlier. Creator "Acrobat 3.0 Scan Plug-in", 0 fonts, 0 words, and 299 of 299 pages have fewer than 200 non-space characters
(A1975101 84 pages, F1975101 62, A1993027 64, F1993027 46, A1996077 24, F1996077 19).
Born-digital: 8 of 8 files from 2005 or later have 4–9 embedded fonts and 13,415–41,288 extracted words. Only 1 of their 337 pages is low-text (F2025088 page 2, OBS-013).

**Method:**
`pdfinfo` (Creator, Producer, Pages); `pdffonts | tail -n +3 | wc -l`; `pdftotext -f i -l i | tr -d '[:space:]' | wc -c` per page; `wc -w`.

**Source / snapshot:**
`registry/collected-files.csv`, 2026-12-11.

**Implication:**
The base text of the Code de commerce (1975) and its first two amendments (1993, 1996) are available only through OCR, in both languages. M03 needs OCR, and the accuracy of OCR'd legal text must be validated by humans (`LD-03`).

**Decision:**
none yet. This is an input to M01 (provenance of OCR'd text) and M03 (OCR engine choice, an ADR then).

**Status:** open

---

### OBS-019 — The French 2005, 2015 and 2022 issues contain the Code de commerce amendments listed by MJ

**Type:** data

**Claim:**
F2005011, F2015071 and F2022032 each contain the amending law that MJ lists (OBS-015), titled "modifiant et complétant l'ordonnance n° 75-59".

**Scope:**
The 3 French issues with a text layer in the Code de commerce dataset.

**Measurement:**
3 of 3 confirmed:
- F2005011 l.80: "Loi n° 05-02 du 27 Dhou El Hidja 1425 correspondant au 6 février 2005 modifiant et complétant l'ordonnance n° 75-59" (75-59 cited 14 times).
- F2015071 l.81: "Loi n° 15-20 du 18 Rabie El Aouel 1437 correspondant au 30 décembre 2015 modifiant et complétant l'ordonnance n° 75-59" (8 times).
- F2022032 l.94: "Loi n° 22-09 du 4 Chaoual 1443 correspondant au 5 mai 2022 modifiant et complétant l'ordonnance n° 75-59 du 26 septembre 1975" (7 times).
The 1975, 1993 and 1996 issues cannot be checked without OCR (OBS-018).

**Method:**
`pdftotext`; `grep -nE "^ *Loi n° (05-02|15-20|22-09)"` and `grep -c 75-59` on the extracted text.

**Source / snapshot:**
FILE-0009, FILE-0011, FILE-0013 (`registry/collected-files.csv`).

**Decision:**
INV-0020, INV-0021 and INV-0022 become content-verified. INV-0011, INV-0018 and INV-0019 stay url-verified until OCR.

**Status:** acted

---

### OBS-020 — Arabic text layers are not directly usable: reversed numbers, presentation forms and one unmapped legacy font

**Type:** data

**Claim:**
Text extracted from Arabic Gazette PDFs that have a text layer needs normalisation before it can be indexed or segmented. In one case (2005) the text is unusable.

**Scope:**
A2005011, A2015071, A2022032, A2025088 (Arabic with a text layer).

**Measurement:**
- **Unusable:** A2005011 has 0 Arabic code points in 20,879 extracted tokens. Its fonts are legacy Mac Arabic (Geezah, KufiStandardGK), so the output is Latin mojibake.
- **Presentation forms** (U+FB50–FDFF, FE70–FEFF) as a share of Arabic code points: A2015071 55.3%, A2022032 5.5%, A2025088 85.0%. Bidi control characters: 12,014 / 9,978 / 24,616.
- **Reversed reference numbers:** "59-75" ×6 (A2005011, in its digits), ×8 (A2015071) for 75-59; "17-25" ×2 for 25-17 (A2025088).
  Mixed digit systems: A2022032 has "٥9-7٥" ×4 and 1,245 Arabic-Indic digits; A2025088 has 7,164.
- **False positive:** "93-08" in A2015071 is part of "293-08", not décret législatif 93-08.

**Method:**
`pdftotext` (default mode); Python count of code-point ranges; `grep -oE "[0-9٠-٩]{2}\s*-\s*[0-9٠-٩]{2}" | sort | uniq -c`; `pdffonts A2005011.pdf`.

**Source / snapshot:**
FILE-0002, FILE-0010, FILE-0012, FILE-0014.

**Implication:**
(1) Arabic processing needs NFKC folding of presentation forms, removal of bidi controls, digit normalisation and logical-order handling of numbers, all as a derived layer that keeps the raw extraction (`LD-03`).
(2) Reference matching must use bounded patterns (the "293-08" case).
(3) A text layer does not guarantee usable text. Each file needs a usability check, with OCR as the fallback.

**Decision:**
none yet. This is an input to M01 (store raw and normalised text separately) and M03 (Arabic normalisation, OCR fallback).

**Status:** open

---

### OBS-021 — Numbered texts are identified by type + "YY-N"; the number alone collides across types

**Type:** data

**Claim:**
Numbered Algerian texts are cited as `<type> n° YY-N`. YY is the last two digits of the year in the text's own date, and N is a sequence that restarts per type.
The same YY-N is reused by different types, so a number without its type does not identify a text.

**Scope:**
References in the 4 French Gazette issues with a text layer: F2005011, F2015071, F2022032, F2025088.

**Measurement:**
372 reference mentions; 162 distinct (type, number) pairs; 161 distinct numbers.
1 number is shared by 2 types: **22-07** = Loi n° 22-07 of 5 May 2022 ("portant découpage judiciaire") and Décret exécutif n° 22-07 of 3 January 2022 (credit allocation).
123 of 123 distinct dated references have a prefix equal to the last two digits of the Gregorian year in their date. 0 of 162 have a prefix that is not 2 digits.
Types seen: loi 67, décret exécutif 36, ordonnance 28, décret présidentiel 22, loi organique 6, décret 2, décret législatif 1.

**Method:**
Regex `(Loi organique|Loi|Ordonnance|Décret législatif|Décret présidentiel|Décret exécutif|Décret|Arrêté…|Décision|Règlement) n° NN-NNNN [du … correspondant au D Month YYYY]`
over line-joined `pdftotext` output. Year check: prefix compared with YYYY mod 100. The collision was confirmed by reading both contexts.

**Source / snapshot:**
FILE-0001, FILE-0009, FILE-0011, FILE-0013.

**Implication:**
A natural key must include the type. A 4-digit year can be derived from the text's date and need not be guessed from the 2-digit prefix.

**Decision:**
Input to M01 investigation I-01 (document identity).

**Status:** acted

---

### OBS-022 — Arrêtés and décisions carry no number, and (type, date) does not identify them

**Type:** data

**Claim:**
Arrêtés (including interministerial ones) and décisions are cited by type and date only. Two different acts can share the same type and date.

**Scope:**
The 3 French issues F2005011, F2015071, F2022032.

**Measurement:**
66 of 66 arrêté/décision mentions are "… du <date>", and 0 are "… n°" (15 + 25 + 26).
Of the 18 acts whose full heading the regex captured, at least 3 (type, date) keys are shared by 2 different acts. For example, F2022032 has 2 different "Arrêté du … 3 mars 2022": one amends an earlier arrêté, the other sets the composition of joint committees.

**Method:**
`grep -oiE "(Arrêté( interministériel)?|Décision) du [0-9]"` versus `"… n° ?[0-9]"`. Distinct headings were extracted with a bounded regex and grouped by (type, Gregorian date).

**Source / snapshot:**
FILE-0009, FILE-0011, FILE-0013.

**Implication:**
Unnumbered acts need an identity component beyond type and date, such as the issuer or an ordinal of first publication. The regex covered 18 of 66 mentions, so 3 is a lower bound.

**Decision:**
Input to M01 investigation I-01 (document identity).

**Status:** acted

---

### OBS-023 — The French Gazette declares itself a translation; the Arabic edition is the original

**Type:** data

**Claim:**
French Gazette issues are labelled "(TRADUCTION FRANÇAISE)" in their masthead, and the price list distinguishes "Edition originale" from "Edition originale et sa traduction".

**Scope:**
The 4 French issues with a text layer (2005–2025).

**Measurement:**
4 of 4 have "TRADUCTION FRANÇAISE" in their first 40 lines. 2 of 4 (2005, 2015) also have "Edition originale et sa traduction" there; F2025088 shows the same wording on its cover (OBS-012 extract).

**Method:**
`head -40 F*.txt | grep -ciE 'TRADUCTION FRAN'`.

**Source / snapshot:**
FILE-0001, FILE-0009, FILE-0011, FILE-0013.

**Implication:**
The Arabic and French expressions are not symmetric. The model must record which expression is the original and which is a translation, and must not treat them as equal.
Scanned French issues (OBS-018) were not checked.

**Decision:**
Input to M01 investigation I-01 (document identity) and I-05.

**Status:** acted

---

### OBS-024 — Reference numbers in Arabic text layers cannot be matched reliably by text

**Type:** data

**Claim:**
In the Arabic editions, the reference number of the edition's own main text is not found in its written order.

**Scope:**
A2015071 (15-20), A2022032 (22-09), A2025088 (25-17).

**Measurement:**
Written order found: 0 of 3. Reversed order ("20-15", "17-25") found in 2 of 3 (2 matches each).
A2022032: 0 matches for 22-09 or 09-22, even after NFKC folding, Arabic-Indic digit folding and bidi-control removal (while 59-75 is found 4 times with bidi controls kept).

**Method:**
`grep -oE "(^|[^0-9])NN-NN([^0-9]|$)"`; Python: `unicodedata.normalize('NFKC')`, digit `str.translate`, removal of U+200E/F and U+202A–E, then regex.

**Source / snapshot:**
FILE-0002, FILE-0012, FILE-0014.

**Implication:**
Linking an Arabic edition to its Work cannot depend on finding the reference number in the Arabic text. The link must come from the publication itself (same Gazette issue number and date, same position) or from human validation.

**Decision:**
Input to M01 investigation I-01 (document identity) and I-05.

**Status:** acted
