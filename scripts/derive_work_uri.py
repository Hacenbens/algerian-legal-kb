#!/usr/bin/env python3
"""Derive canonical Work URIs for inventory rows (M01 I-01, ADR-006, ID-01..ID-03).

Grammar (docs/milestones/m01/i01-document-identity.md):
  numbered work    /dz/{type}/{yyyy}/{n}
  unnumbered work  /dz/{type}/{yyyy-mm-dd}/{issuer}/{k}
  gazette issue    /dz/jora/{yyyy}/{nnn}
  compilation      /dz/compilation/{publisher}/{slug}/{edition}
Usage: python3 scripts/derive_work_uri.py [registry/document-inventory.csv]
Prints one CSV row per inventory row: inventory_id, level, uri, status, reason.
"""
import csv, re, sys

REF = re.compile(r"n°\s*(\d{2}|\d{4})-(\d{1,4})")
COMPILATION_SLUGS = {"CIDTA": "cidta", "CTCA": "ctca", "CPF": "cpf", "CII": "cii", "CE": "ce", "CT": "ct"}


def four_digit_year(prefix: str, row: dict) -> str | None:
    """Expand a 2-digit prefix using a year found in the row's dates (OBS-021); never guess."""
    if len(prefix) == 4:
        return prefix
    years = re.findall(r"(19\d{2}|20\d{2})", " ".join([row["publication_date"], row["effective_date"], row["title"], row["notes"]]))
    for y in years:
        if y[2:] == prefix:
            return y
    return None


def derive(row: dict) -> tuple[str, str, str, str]:
    t, ref = row["document_type"], row["reference"]
    if t == "gazette_issue":
        m = re.match(r"JORA (\d{4})/(\d{3})", ref)
        return ("container", f"/dz/jora/{m.group(1)}/{m.group(2)}", "assigned", "") if m else ("container", "", "pending", "issue not parsed")
    if t == "consolidated_code":
        m = re.match(r"DGI (\w+) (\d{4})", ref)
        if m and m.group(1) in COMPILATION_SLUGS:
            return ("compilation", f"/dz/compilation/dgi/{COMPILATION_SLUGS[m.group(1)]}/{m.group(2)}", "assigned", "")
        return ("compilation", "", "pending", "compilation not split per code yet")
    m = REF.search(ref)
    if not m:
        return ("work", "", "pending", "no official number in the reference (unidentified or unnumbered act)")
    year = four_digit_year(m.group(1), row)
    if not year:
        return ("work", "", "pending", "year prefix cannot be expanded from recorded dates")
    return ("work", f"/dz/{t}/{year}/{int(m.group(2))}", "assigned", "")


def main(path: str) -> None:
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["inventory_id", "level", "uri", "status", "reason"])
    seen: dict[str, str] = {}
    for r in rows:
        level, uri, status, reason = derive(r)
        if uri and uri in seen:
            status, reason = "conflict", f"same URI as {seen[uri]}"
        if uri:
            seen.setdefault(uri, r["inventory_id"])
        out.writerow([r["inventory_id"], level, uri, status, reason])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "registry/document-inventory.csv")
