#!/usr/bin/env python3
"""Profile a Korra opportunity database exported as CSV. Standard library only.

Usage: python3 db_profile.py export.csv [--today 2026-12-07] [--sample 200] [--out report.md]

It answers: how many records, how many duplicates, how complete, which sectors and
states are deepest, how many are still open, how many have a source link, and it
writes a random audit sample for you to check by hand against the sources.
Column names are matched loosely (sector/industry/category, state/location,
deadline/closing/expiry, buyer/agency/organisation, url/link/source, title/description).
"""
import argparse, csv, random, sys
from collections import Counter
from datetime import datetime, date

KEYS = {
    "sector": ("sector", "industry", "category"),
    "state": ("state", "location", "region"),
    "deadline": ("deadline", "closing", "expiry", "expire", "close"),
    "buyer": ("buyer", "agency", "organisation", "organization", "authority", "mda"),
    "url": ("url", "link", "source"),
    "title": ("title", "name", "description", "subject"),
}
FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%m/%d/%Y", "%d %b %Y", "%d %B %Y", "%b %d, %Y", "%Y/%m/%d")

def find(cols, names):
    for c in cols:
        if any(n in c.lower() for n in names):
            return c
    return None

def parse(s):
    s = (s or "").strip()
    for f in FORMATS:
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None

def top(counter, n=10):
    return "\n".join(f"| {k or '(blank)'} | {v} |" for k, v in counter.most_common(n))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("--today", default=None)
    ap.add_argument("--sample", type=int, default=200); ap.add_argument("--out", default="db_report.md")
    a = ap.parse_args()
    today = datetime.strptime(a.today, "%Y-%m-%d").date() if a.today else date.today()
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("No rows found.")
    cols = list(rows[0].keys())
    m = {k: find(cols, v) for k, v in KEYS.items()}
    n = len(rows)
    out = [f"# Database profile\n\nFile: `{a.csv}`. Reference date: {today}. Records: **{n}**.\n",
           "## Columns matched\n" + "\n".join(f"- {k}: `{v}`" for k, v in m.items()),
           "\n## Completeness (blank share per column)\n\n| column | blank % |\n|---|---:|"]
    for c in cols:
        blank = sum(1 for r in rows if not (r.get(c) or "").strip())
        out.append(f"| {c} | {100*blank/n:.0f}% |")
    key = tuple((r.get(m["title"]) or "").strip().lower() + "|" + (r.get(m["buyer"]) or "").strip().lower() for r in rows) if m["title"] else ()
    if key:
        dup = n - len(set(key))
        out.append(f"\n## Duplicates\n\n{dup} records ({100*dup/n:.0f}%) repeat another title and buyer.")
    if m["deadline"]:
        ds = [parse(r.get(m["deadline"])) for r in rows]
        ok = [d for d in ds if d]
        open_ = sum(1 for d in ok if d >= today)
        out.append(f"\n## Freshness\n\n- Deadlines parsed: {len(ok)} of {n}.\n- Still open on {today}: **{open_}** ({100*open_/n:.0f}% of all records).\n- Expired: {len(ok)-open_}.\n- No usable deadline: {n-len(ok)}.")
    else:
        out.append("\n## Freshness\n\nNo deadline column found. Without one you cannot show a buyer that a record is still open.")
    if m["url"]:
        has = sum(1 for r in rows if (r.get(m["url"]) or "").strip().startswith("http"))
        out.append(f"\n## Traceability\n\n{has} records ({100*has/n:.0f}%) have a source link.")
    for k, title in (("sector", "Deepest sectors"), ("state", "Deepest states")):
        if m[k]:
            c = Counter((r.get(m[k]) or "").strip() for r in rows)
            out.append(f"\n## {title}\n\n| value | records |\n|---|---:|\n{top(c)}")
    random.seed(7)
    sample = random.sample(rows, min(a.sample, n))
    with open("audit_sample.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols + ["audit_open_and_correct (Y/N)", "audit_note"])
        w.writeheader()
        for r in sample:
            w.writerow(dict(r, **{"audit_open_and_correct (Y/N)": "", "audit_note": ""}))
    out.append(f"\n## Audit\n\nWrote `audit_sample.csv` with {len(sample)} random records. Open each source, fill the Y/N column, then pass rate = Y / {len(sample)}. Gate 1 needs 90% or more.")
    open(a.out, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"Wrote {a.out} and audit_sample.csv ({n} records).")

if __name__ == "__main__":
    main()
