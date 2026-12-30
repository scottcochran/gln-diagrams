#!/usr/bin/env python3
"""Write diagrams/src/lean-traces.json: each theorem of `Results` followed down through what lies under it.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/trace.py \\
        INDEX DECLARED WHERE CHECKOUT META DOM > OUT

INDEX, DECLARED, CHECKOUT and META are uses.py's; WHERE is declared.py's list of the files that declare each name;
DOM is the compiled dom.c. The output has one trace per theorem under `traces`, in comparator.json's order.

Definitions, kept stable because the poster's checks rest on them (reference, closure and project are uses.py's):

  distance    the least number of references from the theorem to a declaration.
  gate        A is a gate for B if every chain of references from the theorem to B passes through A (A dominates
              B; dom.c). What a declaration gates includes itself. Gates nest: the tree of nearest gates.
  chain       from the theorem, step to the declaration it is the nearest gate of that gates the most, and again
              from there, while that is at least CHAIN_MIN declarations.
  route       a shortest chain of references from the theorem to the first declaration of the chain: built from
              the end, each step back to the user at the previous distance that comes first in the export.
  where       the file of a project declaration: the one file that declares its name (declared.py's rule), else
              the one that declares its longest declared prefix, else, for a private declaration, its module.
              `several` if more than one file declares that name; `unplaced` if no rule applies.
  placement check   a private declaration names its module, so for those the first two rules can be tested: the
              output counts how many they place, and how many of those in the private name's own module.

It is not a kernel and proves nothing; it reads which constants the export's terms mention.
"""
import collections
import json
import pathlib
import subprocess
import sys
import tempfile

import numpy as np

import uses

CHAIN_MIN = 200
N_GATES = 8
NONE = 0xFFFFFFFF


def subtree_sizes(idom, root, weight):
    """For each declaration, the sum of `weight` over what it gates (itself included)."""
    n = len(idom)
    reached = np.flatnonzero(idom != NONE)
    depth = np.full(n, -1, dtype=np.int64)
    depth[root] = 0
    todo = reached[reached != root]
    d = 0
    levels = []
    while todo.size:                                        # a declaration's depth is its gate's, plus one
        d += 1
        now = depth[idom[todo]] == d - 1
        depth[todo[now]] = d
        levels.append(todo[now])
        todo = todo[~now]
    sub = weight.astype(np.int64).copy()
    for lv in reversed(levels):
        np.add.at(sub, idom[lv], sub[lv])
    return sub, depth, len(levels)


def dominators(dom, index, root):
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "idom"
        r = subprocess.run([dom, index, str(root), str(out)], capture_output=True, check=True)
        return np.fromfile(out, dtype=np.uint32).astype(np.int64), json.loads(r.stdout)


def main(index, declared, where, checkout, meta, dom):
    G = uses.graph(index, declared, checkout)
    n, names, dkind, nt, adj, off = (G[k] for k in ("n", "names", "dkind", "nt", "adj", "off"))
    project, roff, radj = G["project"], G["roff"], G["radj"]
    idx = {nm: i for i, nm in enumerate(names)}
    comparator = json.loads((pathlib.Path(checkout) / "comparator.json").read_text(encoding="utf-8"))
    ths = [t for t in comparator["theorem_names"] if t.startswith(uses.NS + ".")]

    # --- where a declaration is
    lines = pathlib.Path(where).read_text(encoding="utf-8").split("\n")
    if lines[0].lstrip("# ").strip() != G["commit"]:
        sys.exit("trace: WHERE and DECLARED were read at different commits")
    at = {}
    for ln in lines[1:]:
        if ln:
            nm, *files = ln.split("\t")
            at[nm] = files
    tracked = set(subprocess.run(["git", "-C", checkout, "ls-files", "*.lean"], capture_output=True, check=True)
                  .stdout.decode().split("\n"))

    def module_of(nm):                                      # _private.<module>.0.<name>
        parts = nm.split(".")
        k = parts.index("0") if "0" in parts else None
        if not nm.startswith("_private.") or k is None:
            return None, None
        f = "/".join(parts[1:k]) + ".lean"
        return (f if f in tracked else None), ".".join(parts[k + 1:])

    def by_name(nm):                                        # the first two rules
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

    memo = {}

    def under_of(i):
        if i not in memo:
            c = uses.closure([i], off, adj, n)
            memo[i] = (int(c.sum()), int((c & project).sum()))
        return memo[i]

    ones = np.ones(n, dtype=np.int64)

    def trace(root):
        # --- under the theorem: distance, the gates
        dist = np.full(n, -1, dtype=np.int64)
        dist[root] = 0
        frontier = np.array([root], dtype=np.int64)
        levels = []
        while frontier.size:
            levels.append({"project": int(project[frontier].sum()), "library": int((~project[frontier]).sum())})
            nxt = np.unique(adj[uses.expand(off[frontier], off[frontier + 1] - off[frontier])])
            nxt = nxt[dist[nxt] < 0]
            dist[nxt] = len(levels)
            frontier = nxt
        under = dist >= 0
        idom, stats = dominators(dom, index, root)
        if stats["reached"] != int(under.sum()) or not ((idom != NONE) == under).all():
            sys.exit("trace: the dominator tree and the closure reach different declarations")
        sub, depth, tree_depth = subtree_sizes(idom, root, ones)
        subp = subtree_sizes(idom, root, project)[0]
        kids_order = np.argsort(idom, kind="stable")        # the declarations by their nearest gate
        kstart = np.searchsorted(idom[kids_order], np.arange(n))
        kend = np.searchsorted(idom[kids_order], np.arange(n), side="right")

        def kids(i):
            k = kids_order[kstart[i]:kend[i]]
            k = k[k != i]
            return k[np.lexsort((k, -sub[k]))]              # the most gated first, then the export's order

        def card(i):
            i = int(i)
            return {"name": names[i], "kind": uses.KINDS[dkind[i]], "project": bool(project[i]),
                    "where": place(i) if project[i] else None, "gates": int(sub[i]), "gates_project": int(subp[i]),
                    "distance": int(dist[i]), "nearest_gate_of": int(kend[i] - kstart[i] - (1 if i == root else 0))}

        top = kids(root)
        chain = []
        cur = root
        while True:
            k = kids(cur)
            if not k.size or sub[k[0]] < CHAIN_MIN:
                break
            cur = int(k[0])
            c = card(cur)
            c["next"] = [int(sub[x]) for x in k[1:3]]       # what the two runners-up gate
            chain.append(c)

        # --- a shortest route to the first declaration of the chain
        route = []
        if chain:
            cur = idx[chain[0]["name"]]
            route = [cur]
            while cur != root:
                users = radj[roff[cur]:roff[cur + 1]]
                users = users[dist[users] == dist[cur] - 1]
                cur = int(users.min())
                route.append(cur)
            route = [{"name": names[i], "kind": uses.KINDS[dkind[i]], "project": bool(project[i]),
                      "where": place(i) if project[i] else None} for i in reversed(route)]

        # --- the theorem's own references, with what lies under each
        mine = adj[off[root]:off[root + 1]]
        direct = {}
        for label, part in (("statement", mine[:nt[root]]), ("proof", mine[nt[root]:])):
            rows = []
            for i in part[project[part]]:
                a, p = under_of(int(i))
                rows.append({**card(i), "under": a, "under_project": p})
            rows.sort(key=lambda r: (-r["under"], r["name"]))
            direct[label] = {"project": rows, "library": int((~project[part]).sum())}

        # --- where what lies under it is
        up = np.flatnonzero(under & project)
        files = collections.Counter(place(int(i)) for i in up)
        dirs = collections.Counter()
        for f, c in files.items():
            dirs[f.split("/")[0] if "/" in f else f] += c
        real = [(f, c) for f, c in files.items() if f not in ("several", "unplaced")]
        first = None
        if top.size:
            first = {"name": names[int(top[0])], "gates": int(sub[top[0]]), "under": int(under.sum())}
        return first, {
            "under": {"all": int(under.sum()), "project": int(up.size), "library": int((under & ~project).sum()),
                      "references": int(stats["edges"])},
            "levels": levels,
            "direct": direct,
            "gates": {"tree_depth": tree_depth, "nearest_gate_is_the_theorem": int(top.size),
                      "largest": [card(i) for i in top[:N_GATES]], "chain": chain},
            "route": route,
            "where": {"directories": dict(sorted(dirs.items())), "files": len(real),
                      "largest_files": [[f, c] for f, c in sorted(real, key=lambda e: (-e[1], e[0]))[:10]]},
        }

    traces, first = {}, {}
    for t in ths:
        short = t[len(uses.NS) + 1:]
        first[short], traces[short] = trace(idx[t])
        print(f"trace: {short}", file=sys.stderr)

    # the placement check, over every private declaration of the project in the export
    tested = agree = 0
    for i in np.flatnonzero(project):
        nm = names[i]
        if nm.startswith("_private."):
            f, bare = module_of(nm)
            got = by_name(bare) if f and bare else None
            if got and got != "several":
                tested += 1
                agree += got == f

    m = json.loads(pathlib.Path(meta).read_text(encoding="utf-8"))
    out = {"export": m, "declared_at": G["commit"], "chain_min": CHAIN_MIN,
           "placement_check": {"private_tested": tested, "in_their_module": int(agree)},
           "first_gate": first, "traces": traces}
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:7])
