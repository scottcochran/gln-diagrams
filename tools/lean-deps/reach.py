#!/usr/bin/env python3
"""Write diagrams/src/lean-reach.json: which theorems of `Results` reach three named declarations, and how.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/reach.py \\
        INDEX DECLARED WHERE CHECKOUT META DOM > OUT

The arguments are trace.py's. The three declarations are TARGETS below: a choice, not a finding. They are asked
about from each theorem of `Results` and from each other, so a root is a theorem or a target.

Definitions, kept stable because the poster's checks rest on them (reference, closure and project are uses.py's;
distance, gate and where are trace.py's; to state is gates.py's):

  uses       a declaration uses a target if the target lies under it (the target uses itself). `users` of a target
             are counted over the whole export; `using`, for a root, over what lies under the root.
  direct     a direct user of a target refers to it. For each: the theorems of `Results` it lies under.
  distance   the least number of references from the root to the target.
  chain      the gates between the root and the target, the root and the target left out, from the root down:
             the declarations every chain of references from the root to the target passes through. Each with
             `gates`, how many declarations under the root it is a gate for (itself included). An empty chain
             says no one declaration other than the root is on every way to the target.
  only_through   how many declarations under the root the target is a gate for (itself included): what the root
             reaches through the target and no other way.
  direct_users   how many of the target's direct users lie under the root.
  apart      whether the root still reaches the target when the other targets are taken out of the graph (a
             root that is one of them stays).
  to_state   whether the target is among what it takes to state the root (gates.py's rule: a theorem met on the
             way counts by its statement alone).
  stated_in  for each target, what it takes to state it by the same rule: the project's declarations by name,
             each with where it is, in the export's order, and how many of the library's.

It is not a kernel and proves nothing; it reads which constants the export's terms mention. That a proof's term
reaches a declaration does not say the theorem needs it: a term can mention what it does not use, and another
proof might avoid it.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

import trace
import uses

TARGETS = ["GaussianFoundations.Seed.claim", "GaussianFoundations.Join.weilBound", "GaussianFoundations.Main.riemann"]
THM = uses.KINDS.index("thm")
AXIOM = uses.KINDS.index("axiom")


def main(index, declared, where, checkout, meta, dom):
    G = uses.graph(index, declared, checkout)
    n, names, dkind, nt, adj, off = (G[k] for k in ("n", "names", "dkind", "nt", "adj", "off"))
    project, is_type, roff, radj = G["project"], G["is_type"], G["roff"], G["radj"]
    idx = {nm: i for i, nm in enumerate(names)}
    comparator = json.loads((pathlib.Path(checkout) / "comparator.json").read_text(encoding="utf-8"))
    ths = [t for t in comparator["theorem_names"] if t.startswith(uses.NS + ".")]
    missing = [t for t in TARGETS if t not in idx]
    if missing:
        sys.exit(f"reach: the export declares no {missing}")
    tx = [idx[t] for t in TARGETS]

    # --- where a declaration is: trace.py's rule, word for word
    lines = pathlib.Path(where).read_text(encoding="utf-8").split("\n")
    if lines[0].lstrip("# ").strip() != G["commit"]:
        sys.exit("reach: WHERE and DECLARED were read at different commits")
    at = {}
    for ln in lines[1:]:
        if ln:
            nm, *files = ln.split("\t")
            at[nm] = files
    tracked = set(subprocess.run(["git", "-C", checkout, "ls-files", "*.lean"], capture_output=True, check=True)
                  .stdout.decode().split("\n"))

    def place(i):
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

    # --- the references it takes to state something: gates.py's rule
    src = np.repeat(np.arange(n, dtype=np.int32), np.diff(off))
    keep = is_type | (dkind[src] != THM)
    sadj = adj[keep]
    soff = np.concatenate([[0], np.cumsum(np.bincount(src[keep], minlength=n))])
    del src, keep

    def without(root, blocked):
        """What the root reaches when the declarations `blocked` are taken out."""
        seen = np.zeros(n, dtype=bool)
        seen[blocked] = True
        seen[root] = True
        frontier = np.array([root], dtype=np.int64)
        while frontier.size:
            nxt = np.unique(adj[uses.expand(off[frontier], off[frontier + 1] - off[frontier])])
            nxt = nxt[~seen[nxt]]
            seen[nxt] = True
            frontier = nxt
        seen[blocked] = False
        return seen

    users = [uses.closure([x], roff, radj, n) for x in tx]
    ones = np.ones(n, dtype=np.int64)
    roots = [(t[len(uses.NS) + 1:], idx[t], True) for t in ths] + [(t, idx[t], False) for t in TARGETS]
    out_from, under_theorem = [], {}
    for label, r, is_theorem in roots:
        dist = np.full(n, -1, dtype=np.int64)
        dist[r] = 0
        frontier, d = np.array([r], dtype=np.int64), 0
        while frontier.size:
            d += 1
            nxt = np.unique(adj[uses.expand(off[frontier], off[frontier + 1] - off[frontier])])
            nxt = nxt[dist[nxt] < 0]
            dist[nxt] = d
            frontier = nxt
        under = dist >= 0
        if is_theorem:
            under_theorem[label] = under
        idom, stats = trace.dominators(dom, index, r)
        if stats["reached"] != int(under.sum()) or not ((idom != trace.NONE) == under).all():
            sys.exit("reach: the dominator tree and the closure reach different declarations")
        sub = trace.subtree_sizes(idom, r, ones)[0]
        mine = adj[off[r]:off[r + 1]]
        stated = uses.closure(mine[:nt[r]], soff, sadj, n)
        to = {}
        for k, x in enumerate(tx):
            if x == r:
                continue
            if not under[x]:
                to[TARGETS[k]] = None
                continue
            chain, cur = [], int(idom[x])
            while cur != r:
                chain.append({"name": names[cur], "gates": int(sub[cur])})
                cur = int(idom[cur])
            others = np.array([y for y in tx if y not in (x, r)], dtype=np.int64)
            du = np.unique(radj[roff[x]:roff[x + 1]])
            to[TARGETS[k]] = {
                "distance": int(dist[x]), "using": int((under & users[k]).sum()),
                "using_project": int((under & users[k] & project).sum()), "chain": chain[::-1],
                "only_through": int(sub[x]), "direct_users": int(under[du].sum()),
                "apart": bool(without(r, others)[x]), "to_state": bool(stated[x]),
            }
        out_from.append({"name": label, "theorem": is_theorem, "under": int(under.sum()), "to": to})
        print(f"reach: {label}", file=sys.stderr)

    out_targets = []
    for k, x in enumerate(tx):
        c = uses.closure([x], off, adj, n)
        du = np.unique(radj[roff[x]:roff[x + 1]])
        mine = adj[off[x]:off[x + 1]]
        st = uses.closure(mine[:nt[x]], soff, sadj, n)
        out_targets.append({
            "stated_in": {"project": [{"name": names[i], "kind": uses.KINDS[dkind[i]], "where": place(int(i))}
                                      for i in np.flatnonzero(st & project)],
                          "library": int((st & ~project).sum())},
            "name": TARGETS[k], "kind": uses.KINDS[dkind[x]], "where": place(x),
            "under": {"all": int(c.sum()), "project": int((c & project).sum())},
            "axioms": sorted(names[j] for j in np.flatnonzero(c & (dkind == AXIOM))),
            "users": {"all": int(users[k].sum()), "project": int((users[k] & project).sum())},
            "direct": sorted(({"name": names[i], "kind": uses.KINDS[dkind[i]], "project": bool(project[i]),
                               "where": place(int(i)) if project[i] else None,
                               "theorems": [t for t, u in under_theorem.items() if u[i]]} for i in du),
                             key=lambda e: e["name"]),
        })
    m = json.loads(pathlib.Path(meta).read_text(encoding="utf-8"))
    out = {"export": m, "declared_at": G["commit"], "targets": out_targets, "from": out_from}
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 7:
        sys.exit(__doc__)
    main(*sys.argv[1:7])
