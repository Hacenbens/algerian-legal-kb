#!/usr/bin/env python3
"""Mechanical governance checks (audit-governance). Run from anywhere in the repo.

FAIL   = a defect; the audit verdict is FAIL and the exit code is 1.
REVIEW = a list to read, not a verdict; the verdict becomes PASS WITH KNOWN GAPS.
The script reports. It never repairs (PR-12).
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LEDGER = ROOT / "records/observations.md"
ADR_DIR = ROOT / "docs/architecture/decisions"
SKILLS = ROOT / ".claude/skills"
ROUTER = ROOT / "CLAUDE.md"
GOV_DIRS = ("CLAUDE.md", "rules", "docs", "records", ".claude/skills")
SKIP = {".git", "node_modules", ".venv", "venv", "data", "dist", "build"}

fails, reviews = [], []


def section(title):
    print(f"\n== {title}")


def fail(msg):
    fails.append(msg)
    print(f"   FAIL: {msg}")


def review(msg):
    reviews.append(msg)
    print(f"   REVIEW: {msg}")


def ok(extra=""):
    print(f"   ok{(' (' + extra + ')') if extra else ''}")


def gov_files(exts=(".md",)):
    out = []
    for top in GOV_DIRS:
        p = ROOT / top
        if p.is_file():
            out.append(p)
        elif p.is_dir():
            out += [f for f in p.rglob("*") if f.is_file() and f.suffix in exts
                    and not SKIP.intersection(f.relative_to(ROOT).parts)]
    return out


def text(p):
    return p.read_text(encoding="utf-8", errors="replace")


def strip_comments(t):
    return re.sub(r"<!--.*?-->", "", t, flags=re.S)


def is_record(p):
    return p == LEDGER or (p.parent == ADR_DIR and p.name.startswith("ADR-"))


files = gov_files((".md", ".yaml", ".yml"))
corpus = {p: strip_comments(text(p)) for p in files}

# 1 ------------------------------------------------------------------------
section("1. rule ids — every cited id is defined in rules/")
defined = {}
for f in sorted((ROOT / "rules").glob("*.md")):
    for rid in re.findall(r"^## ([A-Z]{2}-\d{2})\b", text(f), re.M):
        defined.setdefault(rid, []).append(f.name)
dups = [r for r, fs in defined.items() if len(fs) > 1]
prefixes = sorted({r[:2] for r in defined})
cited = set()
if prefixes:
    rx = re.compile(r"\b(?:%s)-\d{2}\b" % "|".join(prefixes))
    for t in corpus.values():
        cited |= set(rx.findall(t))
dangling = sorted(cited - set(defined))
if dups:
    fail(f"rule ids defined twice: {' '.join(dups)}")
if dangling:
    fail(f"cited but undefined: {' '.join(dangling)}")
if not dups and not dangling:
    ok(f"{len(defined)} rules in {len(prefixes)} domain(s)")

# 2 ------------------------------------------------------------------------
section("2. observation ids — defined once, sequential, every citation resolves")
led = text(LEDGER) if LEDGER.exists() else ""
obs_def = re.findall(r"^### (OBS-\d{3})\b", led, re.M)
obs_cited = set()
for t in corpus.values():
    obs_cited |= set(re.findall(r"\bOBS-\d{3}\b", t))
bad = False
d = [k for k, n in Counter(obs_def).items() if n > 1]
if d:
    fail(f"defined more than once: {' '.join(d)}"); bad = True
nums = [int(o[4:]) for o in obs_def]
if nums and nums != list(range(1, len(nums) + 1)):
    fail("ids are not 001..N in order (EV-03: never reused, never deleted)"); bad = True
dang = sorted(obs_cited - set(obs_def))
if dang:
    fail(f"cited but undefined: {' '.join(dang)}"); bad = True
if not bad:
    ok(f"{len(obs_def)} observation(s)")

# 3 ------------------------------------------------------------------------
section("3. ADR ids — files sequential, indexed, every citation resolves")
adr_files = sorted(ADR_DIR.glob("ADR-[0-9][0-9][0-9]-*.md")) if ADR_DIR.exists() else []
adr_def = [f.name[:7] for f in adr_files]
adr_cited = set()
for t in corpus.values():
    adr_cited |= set(re.findall(r"\bADR-\d{3}\b", t))
bad = False
if [int(a[4:]) for a in adr_def] != list(range(1, len(adr_def) + 1)):
    fail("ADR files are not 001..N"); bad = True
dang = sorted(adr_cited - set(adr_def))
if dang:
    fail(f"cited but undefined: {' '.join(dang)}"); bad = True
idx = text(ADR_DIR / "README.md") if (ADR_DIR / "README.md").exists() else ""
missing = [a for a in adr_def if a not in idx]
if missing:
    fail(f"ADRs missing from the index: {' '.join(missing)}"); bad = True
if not bad:
    ok(f"{len(adr_def)} ADR(s)")

# 4 ------------------------------------------------------------------------
section("4. document paths and links resolve")
broken = []
for p, t in corpus.items():
    if is_record(p) or p.suffix != ".md":
        continue  # records are immutable: their pointers are historical (EV-03)
    t = re.sub(r"```.*?```", "", t, flags=re.S)  # code blocks are examples
    refs = set(re.findall(r"`([A-Za-z0-9_./-]+\.(?:md|ya?ml|py|sh|json|csv|toml))`", t))
    links = {m for m in re.findall(r"\]\(([^)#\s]+)\)", t) if "://" not in m}
    for m in refs | links:
        if not any(c.exists() for c in (ROOT / m, p.parent / m)):
            broken.append(f"{p.relative_to(ROOT)} -> {m}")
if broken:
    fail(f"{len(broken)} broken path(s)")
    for b in sorted(broken):
        print(f"      {b}")
else:
    ok()

# 5 ------------------------------------------------------------------------
section("5. skills — frontmatter, anatomy (PR-10), supporting files referenced, no empty dirs")
n, bad = 0, False
for d in sorted(x for x in SKILLS.iterdir() if x.is_dir()) if SKILLS.exists() else []:
    n += 1
    s = d / "SKILL.md"
    if not s.exists():
        fail(f"{d.name}: no SKILL.md"); bad = True; continue
    t = text(s)
    if not re.search(rf"^name: {re.escape(d.name)}\s*$", t, re.M):
        fail(f"{d.name}: frontmatter name does not match directory"); bad = True
    if not re.search(r"^description:", t, re.M):
        fail(f"{d.name}: no description"); bad = True
    for h in ("TRIGGER", "INPUT", "WORKFLOW", "OUTPUT", "DONE CONDITION"):
        if not re.search(rf"^#+ .*{h}", t, re.M):
            fail(f"{d.name}: missing '{h}' section"); bad = True
    if not re.search(r"\*\*(domain|status)\*\*", t):
        fail(f"{d.name}: no domain/status table"); bad = True
    for sub in d.iterdir():
        if sub.is_dir() and not any(sub.rglob("*")):
            fail(f"{d.name}/{sub.name}/ is empty (PR-10)"); bad = True
    for f in d.rglob("*"):
        if f.is_file() and f.name != "SKILL.md":
            rel = str(f.relative_to(d))
            if rel not in t:
                fail(f"{d.name}: {rel} is not referenced by SKILL.md"); bad = True
if not bad:
    ok(f"{n} skill(s)")

# 6 ------------------------------------------------------------------------
section("6. router — every skill routed, router stays small (PR-09)")
router = strip_comments(text(ROUTER)) if ROUTER.exists() else ""
if not router:
    fail("no CLAUDE.md")
else:
    unrouted = [d.name for d in SKILLS.iterdir() if d.is_dir() and f"`{d.name}`" not in router] if SKILLS.exists() else []
    if unrouted:
        fail(f"skills not in the CLAUDE.md routing table: {' '.join(unrouted)}")
    lines = text(ROUTER).count("\n")
    if lines > 250:
        review(f"CLAUDE.md is {lines} lines — is it still routing, or summarising?")
    if not unrouted and lines <= 250:
        ok(f"{lines} lines")

# 7 ------------------------------------------------------------------------
section("7. precedence stated once (only rules/process.md)")
copies = [str(p.relative_to(ROOT)) for p, t in corpus.items()
          if re.search(r"rules/\s*►\s*docs/business", t) and p.name != "process.md"]
fail(f"precedence copied in: {' '.join(copies)}") if copies else ok()

# 8 ------------------------------------------------------------------------
section("8. open work agrees with the ledger")
entries = re.split(r"^(?=### OBS-\d{3})", led, flags=re.M)
open_ids, resolved = set(), set()
for e in entries:
    m = re.match(r"### (OBS-\d{3})", e)
    if not m:
        continue
    st = re.search(r"\*\*Status:\*\*\s*(\w+)", e)
    if st and st.group(1).lower() in ("open", "blocked"):
        open_ids.add(m.group(1))
    r = re.search(r"\*\*Resolves:\*\*(.*)", e)
    if r:
        resolved |= set(re.findall(r"OBS-\d{3}", r.group(1)))
ow = ROOT / "docs/open-work.md"
listed = set(re.findall(r"OBS-\d{3}", text(ow))) if ow.exists() else set()
miss = sorted((open_ids - resolved) - listed)
fail(f"open in ledger, absent from docs/open-work.md: {' '.join(miss)}") if miss else ok()

# 9 ------------------------------------------------------------------------
section("9. every governing file is visible to git")
try:
    out = subprocess.run(["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--", *GOV_DIRS],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    fail(f"hidden by .gitignore: {' '.join(out[:10])}") if out else ok()
except (subprocess.CalledProcessError, FileNotFoundError):
    review("not a git repository — cannot check")

# 10 -----------------------------------------------------------------------
section("10. REVIEW — unfilled scaffold markers")
fills = Counter()
for p in files:
    fills[str(p.relative_to(ROOT))] += text(p).count("FILL:")
fills = {k: v for k, v in fills.items() if v}
if fills:
    review(f"{sum(fills.values())} FILL marker(s) in {len(fills)} file(s)")
    for k, v in sorted(fills.items()):
        print(f"      {v}  {k}")
else:
    ok()

# 11 -----------------------------------------------------------------------
section("11. REVIEW — normative words outside rules/ with no rule id")
rid = re.compile(r"\b(?:%s)-\d{2}\b" % "|".join(prefixes)) if prefixes else re.compile(r"$^")
hits = Counter()
for p, t in corpus.items():
    rel = p.relative_to(ROOT)
    if rel.parts[0] == "rules" or is_record(p):
        continue
    for para in re.split(r"\n\s*\n", t):
        bold = re.findall(r"\*\*(.+?)\*\*", para, re.S)
        if any(re.search(r"\b(must|never|always)\b", b, re.I) for b in bold) and not rid.search(para):
            hits[str(rel)] += 1
if hits:
    print(f"   {sum(hits.values())} paragraph(s) — a list to read, not a failure")
    for f, c in hits.most_common(6):
        print(f"      {c}  {f}")
else:
    ok()

verdict = "FAIL" if fails else ("PASS WITH KNOWN GAPS" if reviews else "PASS")
print(f"\n== verdict: {verdict}  ({len(fails)} fail, {len(reviews)} review)")
sys.exit(1 if fails else 0)
