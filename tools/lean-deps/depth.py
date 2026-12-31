#!/usr/bin/env python3
"""Write diagrams/src/lean-depth.json: every declaration under the theorems of `Results`, by its distance from
them and by where it is.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/depth.py \\
        INDEX DECLARED WHERE CHECKOUT META TRACES > OUT

INDEX, DECLARED, CHECKOUT and META are uses.py's; WHERE is declared.py's; TRACES is trace.py's output, read for
the names on each theorem's route and chain. Reference, closure and project are uses.py's; `where` is trace.py's
rule, word for word (place() below), so that a declaration is in the same file on T2 to T30 and here.

  distance   the least number of references from any theorem of `Results` to a declaration: 0 for a theorem. A
             breadth-first search from all of them at once. It is at most the distance trace.py gives from one
             theorem, and less when another theorem is nearer.
  sector     for a declaration of the project, the top-level directory of its file; `several` or `unplaced` as
             trace.py gives them; `library` for a declaration that is not the project's.
  cells      per distance and sector: how many declarations, and how many of them are theorems (the export's
             kind `thm`).
  marks      for each name on a route or a chain of lean-traces.json: its distance here, its sector, its kind.
  nearest    for each theorem of `Results`: how many declarations it is a nearest theorem of (ties counted for
             each), and how far the farthest is.

It is not a kernel and proves nothing; it reads which constants the export's terms mention.
"""
import collections
import json
import pathlib
import subprocess
import sys

import numpy as np

import uses

LIBRARY = "library"


def main(index, declared, where, checkout, meta, traces):
    G = uses.graph(index, declared, checkout)
    n, names, dkind, adj, off, project = (G[k] for k in ("n", "names", "dkind", "adj", "off", "project"))
    idx = {nm: i for i, nm in enumerate(names)}
    comparator = json.loads((pathlib.Path(checkout) / "comparator.json").read_text(encoding="utf-8"))
    ths = [t for t in comparator["theorem_names"] if t.startswith(uses.NS + ".")]
    roots = np.array([idx[t] for t in ths], dtype=np.int64)

    # --- where a declaration is: trace.py's rule
    lines = pathlib.Path(where).read_text(encoding="utf-8").split("\n")
    if lines[0].lstrip("# ").strip() != G["commit"]:
        sys.exit("depth: WHERE and DECLARED were read at different commits")
    at = {}
    for ln in lines[1:]:
        if ln:
            nm, *files = ln.split("\t")
            at[nm] = files
    tracked = set(subprocess.run(["git", "-C", checkout, "ls-files", "*.lean"], capture_output=True, check=True)
                  .stdout.decode().split("\n"))

    def module_of(nm):
        parts = nm.split(".")
        k = parts.index("0") if "0" in parts else None
        if not nm.startswith("_private.") or k is None:
            return None, None
        f = "/".join(parts[1:k]) + ".lean"
        return (f if f in tracked else None), ".".join(parts[k + 1:])

    def by_name(nm):
        parts = nm.split(".")
        for k in range(len(parts), 0, -1):
            files = at.get(".".join(parts[:k]))
            if files:
                return files[0] if len(files) == 1 else "several"
        return None

    def place(i):
        nm = names[i]
        if nm.startswith("_private."):
            return module_of(nm)[0] or "unplaced"
        return by_name(nm) or "unplaced"

    def sector(i):
        if not project[i]:
            return LIBRARY
        f = place(i)
        return f.split("/")[0] if "/" in f else f

    # --- distance from the theorems, all at once
    dist = np.full(n, -1, dtype=np.int64)
    dist[roots] = 0
    frontier, levels = roots, []
    while frontier.size:
        levels.append(frontier)
        nxt = np.unique(adj[uses.expand(off[frontier], off[frontier + 1] - off[frontier])])
        nxt = nxt[dist[nxt] < 0]
        dist[nxt] = len(levels)
        frontier = nxt
    under = dist >= 0
    thm = dkind == uses.KINDS.index("thm")

    cells, totals, kinds = [], collections.Counter(), collections.Counter()
    for lv in levels:
        row = collections.defaultdict(lambda: [0, 0])
        for i in lv:
            i = int(i)
            c = row[sector(i)]
            c[0] += 1
            c[1] += bool(thm[i])
            kinds[uses.KINDS[dkind[i]]] += 1
        for k, (a, _) in row.items():
            totals[k] += a
        cells.append({k: {"all": a, "theorems": t} for k, (a, t) in sorted(row.items())})

    # --- the names the traces draw
    tr = json.loads(pathlib.Path(traces).read_text(encoding="utf-8"))
    if tr["declared_at"] != G["commit"]:
        sys.exit("depth: TRACES was read at another commit")
    marks = {}
    for t in tr["traces"].values():
        for e in t["route"] + t["gates"]["chain"]:
            i = idx[e["name"]]
            marks[e["name"]] = {"distance": int(dist[i]), "sector": sector(i), "kind": uses.KINDS[dkind[i]],
                                "where": place(i) if project[i] else None}

    # --- which theorem is nearest: a search from each, kept only where it equals the distance from all
    nearest = {}
    for t, r in zip(ths, roots):
        d1 = np.full(n, -1, dtype=np.int64)
        d1[r] = 0
        frontier, k = np.array([r], dtype=np.int64), 0
        while frontier.size:
            k += 1
            nxt = np.unique(adj[uses.expand(off[frontier], off[frontier + 1] - off[frontier])])
            nxt = nxt[d1[nxt] < 0]
            d1[nxt] = k
            frontier = nxt
        mine = (d1 >= 0) & (d1 == dist)
        nearest[t[len(uses.NS) + 1:]] = {"under": int((d1 >= 0).sum()), "nearest_of": int(mine.sum()),
                                         "farthest": int(d1.max()), "farthest_nearest": int(dist[mine].max())}
        print(f"depth: {t}", file=sys.stderr)

    m = json.loads(pathlib.Path(meta).read_text(encoding="utf-8"))
    out = {"export": m, "declared_at": G["commit"], "theorems": [t[len(uses.NS) + 1:] for t in ths],
           "under": {"all": int(under.sum()), "project": int((under & project).sum()),
                     "library": int((under & ~project).sum()), "by_kind": dict(sorted(kinds.items())),
                     "not_under": int((~under).sum())},
           "depth": len(levels) - 1,
           "sectors": dict(sorted(totals.items())),
           "cells": cells, "marks": dict(sorted(marks.items())), "nearest": nearest}
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:7])
