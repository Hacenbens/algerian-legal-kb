"""Tests for Work URI derivation (M01 I-01, ADR-006, ID-01..ID-03). Each test cites the observation it pins."""
import importlib.util
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("derive_work_uri", ROOT / "scripts" / "derive_work_uri.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def row(**kw):
    base = dict(document_type="law", reference="", title="", publication_date="", effective_date="", notes="")
    base.update(kw)
    return base


def test_obs021_same_number_different_type_gives_distinct_works():
    law = mod.derive(row(document_type="law", reference="Loi n° 22-07", publication_date="2022-05-05"))
    dec = mod.derive(row(document_type="executive_decree", reference="Décret exécutif n° 22-07", publication_date="2022-01-03"))
    assert law[1] == "/dz/law/2022/7"
    assert dec[1] == "/dz/executive_decree/2022/7"
    assert law[1] != dec[1]


def test_obs021_year_is_expanded_from_recorded_dates_never_guessed():
    assert mod.derive(row(document_type="ordinance", reference="Ordonnance n° 75-59", publication_date="1975 (to verify)"))[1] == "/dz/ordinance/1975/59"
    pending = mod.derive(row(document_type="ordinance", reference="Ordonnance n° 75-59"))
    assert pending[2] == "pending" and pending[1] == ""


def test_obs021_leading_zeros_do_not_create_two_identities():
    a = mod.derive(row(reference="Loi n° 22-09", publication_date="2022-05-05"))[1]
    b = mod.derive(row(reference="Loi n° 22-9", publication_date="2022-05-05"))[1]
    assert a == b == "/dz/law/2022/9"


def test_obs022_unnumbered_act_is_not_assigned_from_type_and_date():
    r = mod.derive(row(document_type="ministerial_order", reference="Arrêté du 3 mars 2022", publication_date="2022-03-03"))
    assert r[2] == "pending"


def test_ld05_consolidated_code_is_a_compilation_not_a_work():
    r = mod.derive(row(document_type="consolidated_code", reference="DGI CIDTA 2026"))
    assert r[0] == "compilation" and r[1] == "/dz/compilation/dgi/cidta/2026"


def test_inventory_has_no_uri_conflicts():
    import csv
    rows = list(csv.DictReader(open(ROOT / "registry" / "document-inventory.csv", encoding="utf-8")))
    uris = [mod.derive(r)[1] for r in rows if mod.derive(r)[1]]
    assert len(uris) == len(set(uris))
