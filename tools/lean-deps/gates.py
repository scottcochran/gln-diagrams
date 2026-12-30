#!/usr/bin/env python3
"""Write diagrams/src/lean-gates.json: what the statement of each gate is written in.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/gates.py \\
        INDEX DECLARED WHERE CHECKOUT TRACES > OUT

INDEX, DECLARED, WHERE and CHECKOUT are trace.py's; TRACES is the lean-traces.json it wrote. The gates are the
declarations of the chains of TRACES, each once, in the order the theorems of comparator.json first reach them.

Definitions, kept stable because the posters' checks rest on them (reference, project and where are uses.py's
and trace.py's):

  mentions    the declarations the gate's type refers to: what its statement is written in, one step down.
  to state    what must be read to state a declaration A: what A's type refers to, and from each of those, again,
              what is needed to state it and, unless it is a theorem, what its value refers to. A theorem met on
              the way counts by its statement alone: its proof is not needed to say what it states. A itself is
              not counted.
  depth       the least number of such steps from the gate to a declaration needed to state it.
  tree        for the first gate of each theorem's chain (the theorem's own restatement in `Results` passed over):
              every declaration of the project needed to state it, with its step (that least number), `from` (of
              the declarations one step nearer that refer to it, the one that comes first in the export; the gate
              itself at step 1), `users` (how many of the declarations needed, the gate included, refer to it) and
              `needs` (how many declarations of the project it takes to state it, by the same rule: for a theorem
              its type, for anything else its type and value) and `mentions` (every declaration its type refers
              to, the library's included: what its own statement is written in).
  library     for the same gates, the library's declarations needed to state the gate: `by_root`, how many by the
              first part of their name (a private name counts under `_private`); `direct`, how many of them the
              gate or a declaration of the project needed to state it refers to (by a reference that counts), and
              `most_used`, the LIBRARY_TOP of those that the most of them refer to, then by name.

It is not a kernel and proves nothing; it reads which constants the export's terms mention.
"""
import collections
import json
import pathlib
import subprocess
import sys

import numpy as np

import uses

THM = uses.KINDS.index("thm")
LIBRARY_TOP = 24


def main(index, declared, where, checkout, traces):
    G = uses.graph(index, declared, checkout)
    n, names, dkind, nt, adj, off = (G[k] for k in ("n", "names", "dkind", "nt", "adj", "off"))
    project, is_type, roff, radj = G["project"], G["is_type"], G["roff"], G["radj"]
    idx = {nm: i for i, nm in enumerate(names)}
    T = json.loads(pathlib.Path(traces).read_text(encoding="utf-8"))
    if T["declared_at"] != G["commit"]:
        sys.exit("gates: TRACES and DECLARED were read at different commits")

    lines = pathlib.Path(where).read_text(encoding="utf-8").split("\n")
    if lines[0].lstrip("# ").strip() != G["commit"]:
        sys.exit("gates: WHERE and DECLARED were read at different commits")
    at = {}
    for ln in lines[1:]:
        if ln:
            nm, *files = ln.split("\t")
            at[nm] = files
    tracked = set(subprocess.run(["git", "-C", checkout, "ls-files", "*.lean"], capture_output=True, check=True)
                  .stdout.decode().split("\n"))

    def place(i):                                           # trace.py's `where`
        nm = names[i]
        parts = nm.split(".")
        if nm.startswith("_private."):
            k = parts.index("0") if "0" in parts else None
            f = "/".join(parts[1:k]) + ".lean" if k else None
            return f if f in tracked else "unplaced"
        for k in range(len(parts), 0, -1):
            files = at.get(".".join(parts[:k]))
            if files:
                return files[0] if len(files) == 1 else "several"
        return "unplaced"

    # the references needed to state something: every one from a type, and those from a value that is not a proof
    src = np.repeat(np.arange(n, dtype=np.int32), np.diff(off))
    keep = is_type | (dkind[src] != THM)
    del src
    sadj = adj[keep]
    soff = np.concatenate([[0], np.cumsum(np.bincount(np.repeat(np.arange(n), np.diff(off))[keep], minlength=n))])
    del keep

    def spread(seeds):
        dist = np.full(n, -1, dtype=np.int64)
        dist[seeds] = 1
        frontier, d, levels = seeds, 1, []
        while frontier.size:
            levels.append({"project": int(project[frontier].sum()), "library": int((~project[frontier]).sum())})
            nxt = np.unique(sadj[uses.expand(soff[frontier], soff[frontier + 1] - soff[frontier])])
            nxt = nxt[dist[nxt] < 0]
            d += 1
            dist[nxt] = d
            frontier = nxt
        return dist, levels

    def tree(i):
        dist, _ = spread(np.unique(adj[off[i]:off[i] + nt[i]]))
        mine = np.flatnonzero((dist > 0) & project)
        inside = dist > 0
        rows = []
        for j in mine:
            j = int(j)
            users = np.unique(radj[roff[j]:roff[j + 1]])
            # of those, the ones whose reference to j is one needed to state them
            users = np.array([u for u in users if (inside[u] or u == i) and
                              j in (adj[off[u]:off[u] + nt[u]] if u == i else sadj[soff[u]:soff[u + 1]])],
                             dtype=np.int64)
            near = users[(dist[users] == dist[j] - 1) & (users != i)] if dist[j] > 1 else np.array([i])
            d2, _ = spread(np.unique(sadj[soff[j]:soff[j + 1]]))
            d2[j] = -1
            rows.append({"name": names[j], "kind": uses.KINDS[dkind[j]], "where": place(j), "step": int(dist[j]),
                         "from": names[int(near.min())], "users": int(users.size),
                         "needs": int(((d2 > 0) & project).sum()),
                         "mentions": sorted(names[int(x)] for x in np.unique(adj[off[j]:off[j] + nt[j]]))})
        rows.sort(key=lambda r: (r["step"], r["name"]))
        lib = np.flatnonzero(inside & ~project)
        roots = collections.Counter(names[int(j)].split(".")[0] for j in lib)
        seen = collections.Counter()
        for u in [i] + [int(j) for j in mine]:
            refs = np.unique(adj[off[u]:off[u] + nt[u]] if u == i else sadj[soff[u]:soff[u + 1]])
            seen.update(int(j) for j in refs[~project[refs]])
        top = sorted(seen.items(), key=lambda e: (-e[1], names[e[0]]))[:LIBRARY_TOP]
        return rows, {"all": int(lib.size), "by_root": dict(sorted(roots.items(), key=lambda e: (-e[1], e[0]))),
                      "direct": len(seen), "most_used": [{"name": names[j], "users": c} for j, c in top]}

    def to_state(i):
        dist, levels = spread(np.unique(adj[off[i]:off[i] + nt[i]]))
        c = dist > 0
        cp = c & project
        return {"all": int(c.sum()), "project": int(cp.sum()), "library": int((c & ~project).sum()),
                "project_by_kind": {uses.KINDS[k]: int((cp & (dkind == k)).sum()) for k in range(len(uses.KINDS))
                                    if (cp & (dkind == k)).any()},
                "depth": len(levels), "levels": levels}

    gates, order = {}, []
    for t, tr in T["traces"].items():
        for c in tr["gates"]["chain"]:
            nm = c["name"]
            if nm in gates:
                continue
            i = idx[nm]
            mine = np.unique(adj[off[i]:off[i] + nt[i]])
            rows = [{"name": names[j], "kind": uses.KINDS[dkind[j]], "where": place(int(j))}
                    for j in mine[project[mine]]]
            rows.sort(key=lambda r: r["name"])
            order.append(nm)
            gates[nm] = {"kind": uses.KINDS[dkind[i]], "project": bool(project[i]),
                         "mentions": {"project": rows, "library": int((~project[mine]).sum())},
                         "to_state": to_state(i)}
        print(f"gates: {t}", file=sys.stderr)

    firsts = []
    for t, tr in T["traces"].items():
        ch = [c["name"] for c in tr["gates"]["chain"] if not c["name"].startswith(uses.NS + ".")]
        if ch[0] not in firsts:
            firsts.append(ch[0])
    for nm in firsts:
        gates[nm]["tree"], gates[nm]["library"] = tree(idx[nm])
        print(f"gates: tree of {nm}", file=sys.stderr)

    out = {"export": T["export"], "declared_at": G["commit"], "order": order, "first_gates": firsts, "gates": gates}
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:6])
