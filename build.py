#!/usr/bin/env python3
"""Rebuild index.html from the ONOS CSV.
Usage: python build.py [path/to/new_ONOS_list.csv]
Needs only Python 3 (no packages)."""
import csv, io, json, sys, pathlib
root = pathlib.Path(__file__).parent
src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data" / "APC_Journal_Titles.csv"
text = src.read_text(encoding="utf-8-sig")
lines = text.splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith('"Journal Title"') or l.startswith("Journal Title"))
note = next((l.strip('"') for l in lines[:start] if "Downloaded" in l), "")
rows = []
for r in csv.DictReader(io.StringIO("\n".join(lines[start:]))):
    if not (r.get("Journal Title") or "").strip():
        continue
    rows.append([(r.get(k) or "").strip() for k in
                 ["Journal Title", "Print ISSN", "Online ISSN", "Subjects", "Provider Name", "Title URL"]])
data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = (root / "src" / "template.html").read_text(encoding="utf-8").replace("__DATA__", data)
(root / "index.html").write_text(html, encoding="utf-8")
print(f"Built index.html with {len(rows)} journals. {note}")
