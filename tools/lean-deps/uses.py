#!/usr/bin/env python3
"""Write diagrams/src/lean-uses.json: which theorem of `Results` uses which, read from the solution export.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/uses.py INDEX DECLARED CHECKOUT META > OUT

INDEX is the directory refs.c wrote from the export, DECLARED the list declared.py wrote from the sources, CHECKOUT
the gln checkout (for comparator.json and the directory names), META a JSON file with the export's checksums and
refs.c's counts, copied into the output with the commit DECLARED was read at.

Definitions, kept stable because the posters' checks rest on them:

  reference   declaration A refers to B if A's type or A's value mentions the constant B, or projects from the
              structure B (refs.c). A reference from the type is a statement reference, from the value a proof
              reference.
  closure     the declarations reached from a theorem by following references of both kinds, the theorem included.
  project     a declaration is the project's if (1) its name, or a prefix of its name by components, is a name the
              sources declare (declared.py), or (2) it is private to a module of one of the checkout's directories
              (`_private.<Dir>.…`), or (3) it refers, directly or through others, to a declaration of (1) or (2):
              the library cannot depend on the project. Every other declaration is the library's (Lean, Mathlib
              and its dependencies). The run stops if a declaration private to a module outside the checkout's
              directories comes out as the project's, which would mean a name of (1) is the library's.
  own         a project declaration in the closure of exactly one of the theorems that restate no other.
  expressions the export writes a declaration's new expressions just before the declaration; `project_expressions`
              is how many it writes for the project's declarations in a closure (refs.c's d.size). A measure of
              how much term there is, not of proof length as written.

It is not a kernel and proves nothing; it reads which constants the export's terms mention.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

KINDS = ["thm", "def", "opaque", "axiom", "quot", "inductive", "ctor", "recursor"]
NS = "Results"


def load(index):
    d = pathlib.Path(index)
    npre = np.fromfile(d / "n.pre", dtype=np.uint32)
    noff = np.fromfile(d / "n.off", dtype=np.uint64)
    blob = (d / "n.blob").read_bytes()
    dname = np.fromfile(d / "d.name", dtype=np.uint32)
    dkind = np.fromfile(d / "d.kind", dtype=np.uint8)
    nt = np.fromfile(d / "d.nt", dtype=np.uint32).astype(np.int64)
    nv = np.fromfile(d / "d.nv", dtype=np.uint32).astype(np.int64)
    size = np.fromfile(d / "d.size", dtype=np.uint32).astype(np.int64)
    refs = np.fromfile(d / "refs", dtype=np.uint32)
    return npre, noff, blob, dname, dkind, nt, nv, size, refs


def full_names(ids, npre, noff, blob):
    """The dotted name of each name id, by its chain of prefixes."""
    memo = {0: ""}

    def name(i):
        chain = []
        while i not in memo:
            chain.append(i)
            i = int(npre[i])
        base = memo[i]
        for j in reversed(chain):
            comp = blob[int(noff[j]):int(noff[j + 1])].decode("utf-8", "replace")
            base = f"{base}.{comp}" if base else comp
            memo[j] = base
        return base

    return [name(int(i)) for i in ids]


def expand(starts, counts):
    """The concatenation of the ranges [starts[i], starts[i] + counts[i])."""
    total = int(counts.sum())
    if not total:
        return np.empty(0, dtype=np.int64)
    out = np.ones(total, dtype=np.int64)
    ends = np.cumsum(counts)
    keep = counts > 0
    first = (ends - counts)[keep]
    out[first] = starts[keep]
    out[first[1:]] -= (starts[keep] + counts[keep] - 1)[:-1]
    return np.cumsum(out)


def closure(seeds, off, adj, n):
    """A boolean array: what is reached from the seeds along adj (CSR with offsets off), the seeds included."""
    seen = np.zeros(n, dtype=bool)
    frontier = np.unique(np.asarray(seeds, dtype=np.int64))
    seen[frontier] = True
    while frontier.size:
        nxt = adj[expand(off[frontier], off[frontier + 1] - off[frontier])]
        nxt = np.unique(nxt)
        nxt = nxt[~seen[nxt]]
        seen[nxt] = True
        frontier = nxt
    return seen


def graph(index, declared, checkout, classify_only=False):
    """The export's reference graph and the project's declarations: what main and trace.py both start from."""
    npre, noff, blob, dname, dkind, nt, nv, size, refs = load(index)
    n = len(dname)
    names = full_names(dname, npre, noff, blob)
    if len(set(names)) != n:
        sys.exit("uses: a name is declared twice in the export")
    decl_of = np.full(len(npre) + 1, -1, dtype=np.int32)    # 32-bit: there are hundreds of millions of references
    decl_of[dname] = np.arange(n, dtype=np.int32)
    adj = decl_of[refs]
    del refs
    if (adj < 0).any():
        sys.exit(f"uses: {int((adj < 0).sum())} references to names the export does not declare")
    cnt = nt + nv
    off = np.concatenate([[0], np.cumsum(cnt)])
    src = np.repeat(np.arange(n, dtype=np.int32), cnt)
    is_type = np.zeros(len(adj), dtype=bool)
    is_type[expand(off[:-1], nt)] = True

    # --- the project's declarations
    lines = pathlib.Path(declared).read_text(encoding="utf-8").split("\n")
    commit = lines[0].lstrip("# ").strip()
    head = subprocess.run(["git", "-C", checkout, "rev-parse", "HEAD"], capture_output=True, check=True)
    if head.stdout.decode().strip() != commit:
        sys.exit(f"uses: {declared} was read at {commit}, the checkout is at {head.stdout.decode().strip()}")
    P = set(lines[1:])
    P.discard("")
    dirs = sorted(p.name for p in pathlib.Path(checkout).iterdir() if p.is_dir() and not p.name.startswith("."))
    seed = np.zeros(n, dtype=bool)
    lib_private = np.zeros(n, dtype=bool)
    by_rule = {"declared": 0, "prefix declared": 0, "private to a project module": 0}
    for i, nm in enumerate(names):
        if nm.startswith("_private."):
            if nm.split(".")[1] in dirs:
                seed[i] = True
                by_rule["private to a project module"] += 1
            else:
                lib_private[i] = True
            continue
        if nm in P:
            seed[i] = True
            by_rule["declared"] += 1
            continue
        parts = nm.split(".")
        for k in range(len(parts) - 1, 0, -1):
            if ".".join(parts[:k]) in P:
                seed[i] = True
                by_rule["prefix declared"] += 1
                break
    order = np.argsort(adj, kind="stable")                  # the reversed graph, to go from the used to the users
    radj = src[order]
    del order, src
    roff = np.concatenate([[0], np.cumsum(np.bincount(adj, minlength=n))])
    project = closure(np.flatnonzero(seed), roff, radj, n)
    by_rule["refers to one of those"] = int(project.sum() - seed.sum())
    bad = np.flatnonzero(project & lib_private)
    if bad.size:
        sys.exit(f"uses: {bad.size} declarations private to a library module come out as the project's, "
                 f"e.g. {[names[i] for i in bad[:5]]}: a declared name is the library's")

    if classify_only:                                       # for a run on a prefix of the export
        print(json.dumps({"declarations": n, "project": int(project.sum()), "by_rule": by_rule,
                          "references": int(len(adj))}))
        return None
    return dict(n=n, names=names, dkind=dkind, nt=nt, size=size, adj=adj, off=off, is_type=is_type, roff=roff,
                radj=radj, project=project, by_rule=by_rule, commit=commit, dirs=dirs)


def main(index, declared, checkout, meta):
    G = graph(index, declared, checkout, "--classify-only" in sys.argv)
    if G is None:
        return
    n, names, dkind, nt, size, adj, off = (G[k] for k in ("n", "names", "dkind", "nt", "size", "adj", "off"))
    is_type, project, by_rule, commit, dirs = (G[k] for k in ("is_type", "project", "by_rule", "commit", "dirs"))
    # --- the theorems
    comparator = json.loads((pathlib.Path(checkout) / "comparator.json").read_text(encoding="utf-8"))
    idx = {nm: i for i, nm in enumerate(names)}
    missing = [t for t in comparator["theorem_names"] if t not in idx]
    if missing:
        sys.exit(f"uses: the export lacks {len(missing)} of comparator.json's theorems, e.g. {missing[:5]}")
    ths = [t for t in comparator["theorem_names"] if t.startswith(NS + ".")]
    tid = np.array([idx[t] for t in ths])
    reach = np.stack([closure([i], off, adj, n) for i in tid])
    axioms = np.flatnonzero(dkind == 3)
    out_t = []
    for k, t in enumerate(ths):
        i = int(tid[k])
        mine = adj[off[i]:off[i + 1]]
        tref, vref = mine[:nt[i]], mine[nt[i]:]
        c = reach[k]
        cp = c & project
        out_t.append({
            "name": t[len(NS) + 1:], "kind": KINDS[dkind[i]],
            "statement_refs": {"project": sorted(names[j] for j in tref if project[j]),
                               "library": int((~project[tref]).sum())},
            "proof_refs": {"project": sorted(names[j] for j in vref if project[j]),
                           "library": int((~project[vref]).sum())},
            "closure": {"all": int(c.sum()), "project": int(cp.sum()), "library": int((c & ~project).sum()),
                        "project_theorems": int((cp & (dkind == 0)).sum()),
                        "project_definitions": int((cp & (dkind == 1)).sum()),
                        "project_expressions": int(size[cp].sum())},
            "axioms": sorted(names[j] for j in axioms if c[j]),
        })
    short = [t[len(NS) + 1:] for t in ths]
    # the theorems that restate no other: a statement written with `type_of%` holds the restated statement itself,
    # not a reference to the theorem, so the export cannot tell; the sources can (gln.py's reading of them)
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "diagrams" / "src"))
    import gln
    g = gln.load()
    if [t.name for t in g.theorems] != short:
        sys.exit("uses: the theorems of Results differ between the sources and comparator.json")
    base = [k for k, t in enumerate(g.theorems) if not t.composite]
    rp = reach & project
    shared = (rp.astype(np.int32) @ rp.T.astype(np.int32))
    times = rp[base].sum(axis=0)                            # in how many of the base theorems' closures
    for k, t in enumerate(out_t):
        t["reaches"] = [short[j] for j in range(len(ths)) if j != k and reach[k, tid[j]]]
        t["own"] = int((rp[k] & (times == 1)).sum()) if k in base else None
    union = rp.any(axis=0)
    hist = np.bincount(times[union], minlength=len(base) + 1)

    # every project theorem the proofs of two or more base theorems refer to directly
    cited = {}
    for k in base:
        for nm in out_t[k]["proof_refs"]["project"]:
            if dkind[idx[nm]] == 0:
                cited.setdefault(nm, []).append(short[k])
    m = json.loads(pathlib.Path(meta).read_text(encoding="utf-8"))
    out = {
        "export": m, "declared_at": commit, "project_directories": dirs,
        "declarations": {"all": n, "project": int(project.sum()), "library": int(n - project.sum()),
                         "by_kind": {KINDS[k]: int((dkind == k).sum()) for k in range(len(KINDS))},
                         "project_by_kind": {KINDS[k]: int((project & (dkind == k)).sum()) for k in range(len(KINDS))},
                         "project_by_rule": by_rule, "references": int(len(adj)),
                         "statement_references": int(is_type.sum())},
        "axioms": sorted(names[j] for j in axioms),
        "comparator_names_in_export": len(comparator["theorem_names"]),
        "theorems": out_t,
        "base": [short[k] for k in base],
        "shared": {short[a]: {short[b]: int(shared[a, b]) for b in range(len(ths))} for a in range(len(ths))},
        "union": {"project": int(union.sum()), "in_every_base_closure": int(hist[len(base)]),
                  "by_number_of_base_closures": [int(x) for x in hist]},
        "cited_by_several": {nm: v for nm, v in sorted(cited.items()) if len(v) > 1},
    }
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:5])
