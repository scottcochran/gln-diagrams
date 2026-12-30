#!/usr/bin/env python3
"""Write the provenance of a run of refs.c: the export's checksums and counts, checked against the page's.

    python3 tools/lean-deps/meta.py DATA_DIR diagrams/src/sutherland.json > DATA_DIR/meta.json

Stops if the compressed or uncompressed sha256, the number of lines or the number of declarations differs from
what Sutherland's page states (the page's declarations are the export's declaration lines, `records` here) (as tools/read-page.py recorded it): the file read is then not the export the page
describes.
"""
import json
import pathlib
import sys

d, page = pathlib.Path(sys.argv[1]), json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
counts = json.loads((d / "refs-counts.json").read_text())
got = {"compressed": (d / "compressed.sha256").read_text().strip(),
       "uncompressed": (d / "uncompressed.sha256").read_text().strip()}
ex = page["export"]
problems = [f"sha256 {k}: {got[k]}, the page says {ex['sha256'][k]}" for k in got if got[k] != ex["sha256"][k]]
if counts["lines"] != ex["lines"]:
    problems.append(f"lines: {counts['lines']}, the page says {ex['lines']}")
if counts["records"] != ex["declarations"]:      # the page counts declaration lines: an inductive record is one
    problems.append(f"declaration records: {counts['records']}, the page says {ex['declarations']}")
if problems:
    sys.exit("meta: the file read is not the export the page describes:\n  " + "\n  ".join(problems))
print(json.dumps({"url": page["url"] + "exports/Results-solution.ndjson.zst", "sha256": got, "counts": counts,
                  "library_commit": page["library"]["commit"], "page_updated": page["updated"]},
                 indent=1, sort_keys=True))
