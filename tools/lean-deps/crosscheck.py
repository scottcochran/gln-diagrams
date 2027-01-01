#!/usr/bin/env python3
"""Write diagrams/src/lean-crosscheck.json: our reading of the solution export beside another reading of it, the
dependency graph that leenathomas01/gln-proof-forensics publishes with its release v0.1.0.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/crosscheck.py \\
        INDEX CHECKOUT META ARCHIVE > OUT

INDEX, CHECKOUT and META are uses.py's. ARCHIVE is `gln-dependency-graph.tar` as downloaded from the release (URL
below), kept outside the tree. The run stops unless it hashes to ARCHIVE_SHA256, which is what that repository's
`SHA256SUMS.txt` and GitHub's digest of the asset both give, and unless the archive's own PROVENANCE.txt names the
commit of gln and the export (compressed sha256, lines) that META and the checkout name. Its files are read from
the archive itself, unpacked in memory with `zstd`; nothing of it is run. About nine minutes and 12 GB of memory.

Their graph (their `parse_export.cpp` and `compact_graph.cpp`, which this tool does not use): one **node** per
declaration line of the export, so an inductive type, its constructors and its recursors are one node; `dn.tsv`
gives each node's kind and names; node i uses `edges.bin[off[i] .. off[i+1]]`, the first `nt[i]` of them from its
statement. Ours (refs.c): one declaration per name, with the references of its type and of its value.

What is compared, and the words the output uses:

  names        every name of ours must be a name of one of their nodes, and the reverse; that gives each of our
               declarations its node. `same_order`: the nodes are met in order as our declarations are.
  references   ours, each taken from declaration to node at both ends, as a set of (node, node) pairs, beside the
               set their file gives. `theirs_written` counts their file's entries: a pair is written once for
               each name of the target it mentions, so a set has fewer. `within_a_node` are pairs from a node to
               itself (a constructor mentions its type).
  statement references   the same for the references of a type alone, over the nodes that hold one declaration
               (for a node of several, their file does not say which references are a statement's).
  theorems     for each theorem of `Results`: `declarations`, what lies under it by our rule (uses.py's closure,
               declaration by declaration); `nodes`, the nodes those declarations are in; `whole`, what lies under
               it in our references when a node reached is reached whole; `theirs`, the same closure on their
               graph; `report`, the figure their `reports/bottlenecks.txt` prints.
  only_whole   the nodes `whole` holds and `nodes` does not, by first name, with the theorems each is under.

It is not a kernel and proves nothing. Two programs that read the same file agree or do not; neither checks it.
"""
import hashlib
import io
import json
import pathlib
import re
import subprocess
import sys
import tarfile

import numpy as np

import uses

REPOSITORY = "leenathomas01/gln-proof-forensics"
RELEASE = "v0.1.0"
ARCHIVE = "gln-dependency-graph.tar"
ARCHIVE_SHA256 = "564bc1dae8526eff15cf2af63336f0d175245f4923b937a9504a7ca6af735431"
TOP = "gln-dependency-graph/"
KIND = {"thm": "T", "def": "D", "opaque": "O", "axiom": "A", "quot": "Q", "inductive": "I", "ctor": "I",
        "recursor": "I"}                                    # our kinds as their dn.tsv writes them
SHIFT = 1 << 32


def unpack(tar, name):
    """A member of the archive, through zstd if it is compressed. Returns the bytes and their sha256."""
    raw = tar.extractfile(TOP + name).read()
    if name.endswith(".zst"):
        r = subprocess.run(["zstd", "-dc", "--long=27"], input=raw, capture_output=True)
        if r.returncode:
            sys.exit(f"crosscheck: zstd failed on {name}: {r.stderr.decode('utf-8', 'replace').strip()}")
        raw = r.stdout
    return raw, hashlib.sha256(raw).hexdigest()


def one(pattern, text, what):
    m = re.search(pattern, text, re.M)
    if not m:
        sys.exit(f"crosscheck: the archive's {what} has no line matching {pattern!r}")
    return m.group(1)


def csr(keys, n):
    """Sorted distinct (source, target) keys as offsets and targets."""
    return np.searchsorted(keys >> 32, np.arange(n + 1)), keys & (SHIFT - 1)


def main(index, checkout, meta, archive):
    m = json.loads(pathlib.Path(meta).read_text(encoding="utf-8"))
    blob = pathlib.Path(archive).read_bytes()
    held = hashlib.sha256(blob).hexdigest()
    if held != ARCHIVE_SHA256:
        sys.exit(f"crosscheck: {archive} hashes to {held}, the release's {ARCHIVE} to {ARCHIVE_SHA256}")
    tar = tarfile.open(fileobj=io.BytesIO(blob))
    files = {}
    prov, files["PROVENANCE.txt"] = unpack(tar, "PROVENANCE.txt")
    readme, files["README.md"] = unpack(tar, "README.md")
    report, files["reports/bottlenecks.txt"] = unpack(tar, "reports/bottlenecks.txt")
    prov, readme, report = (b.decode("utf-8") for b in (prov, readme, report))
    theirs = {
        "repository": REPOSITORY, "release": RELEASE,
        "url": f"https://github.com/{REPOSITORY}/releases/tag/{RELEASE}",
        "archive": {"name": ARCHIVE, "size": len(blob), "sha256": held},
        "gln_commit": one(r"^gln commit\s+([0-9a-f]{40})$", prov, "PROVENANCE.txt"),
        "export_sha256_compressed": one(r"^sha256 \(\.zst[^)]*\)\s+([0-9a-f]{64})$", prov, "PROVENANCE.txt"),
        "export_lines": int(one(r"^export downloaded .*; lines (\d+)$", prov, "PROVENANCE.txt")),
        "tools_written_with": one(r"scripts were written with (Claude)\b", readme, "README.md"),
    }
    head = subprocess.run(["git", "-C", checkout, "rev-parse", "HEAD"], capture_output=True, check=True)
    if theirs["gln_commit"] != head.stdout.decode().strip():
        sys.exit(f"crosscheck: their graph is of gln at {theirs['gln_commit']}, the checkout is elsewhere")
    if (theirs["export_sha256_compressed"] != m["sha256"]["compressed"]
            or theirs["export_lines"] != m["counts"]["lines"]):
        sys.exit("crosscheck: their graph was read from another export than ours")

    # --- ours
    npre, noff, nblob, dname, dkind, nt, nv, size, refs = uses.load(index)
    n = len(dname)
    names = uses.full_names(dname, npre, noff, nblob)
    decl_of = np.full(len(npre) + 1, -1, dtype=np.int64)
    decl_of[dname] = np.arange(n)
    tgt = decl_of[refs]
    n_refs = len(refs)
    del refs
    if (tgt < 0).any():
        sys.exit("crosscheck: references to names the export does not declare")
    cnt = nt + nv
    ro = np.concatenate([[0], np.cumsum(cnt)])

    # --- theirs
    raw, files["graph/dn.tsv"] = unpack(tar, "graph/dn.tsv.zst")
    node_of, first, kinds = {}, [], []
    for i, line in enumerate(raw.decode("utf-8").split("\n")[:-1]):
        parts = line.split("\t")
        kinds.append(parts[0])
        first.append(parts[1])
        for p in parts[1:]:
            if p in node_of:
                sys.exit(f"crosscheck: their graph gives the name {p} to two nodes")
            node_of[p] = i
    N = len(first)
    raw, files["graph/off.bin"] = unpack(tar, "graph/off.bin.zst")
    toff = np.frombuffer(raw, dtype=np.uint64).astype(np.int64)
    raw, files["graph/edges.bin"] = unpack(tar, "graph/edges.bin.zst")
    tedges = np.frombuffer(raw, dtype=np.int32).astype(np.int64)
    raw, files["graph/nt.bin"] = unpack(tar, "graph/nt.bin.zst")
    tnt = np.frombuffer(raw, dtype=np.uint32).astype(np.int64)
    del raw, blob
    if len(toff) != N + 1 or toff[-1] != len(tedges) or len(tnt) != N:
        sys.exit("crosscheck: their graph's files do not fit each other")
    theirs["files"] = dict(sorted(files.items()))

    # --- the names: each of our declarations in its node
    ours_set = set(names)
    only_ours = sorted(x for x in names if x not in node_of)
    only_theirs = sorted(x for x in node_of if x not in ours_set)
    if only_ours or only_theirs:
        sys.exit(f"crosscheck: {len(only_ours)} of our names are no node's ({only_ours[:5]}), {len(only_theirs)} "
                 f"of theirs are not ours ({only_theirs[:5]}): the two cannot be laid side by side")
    node = np.array([node_of[x] for x in names], dtype=np.int64)
    per = np.bincount(node, minlength=N)
    ours_kind = np.array([KIND[uses.KINDS[k]] for k in dkind])
    out_names = {"ours": n, "theirs": len(node_of), "only_ours": 0, "only_theirs": 0,
                 "same_order": bool((np.diff(node) >= 0).all()),
                 "kinds_differing": int((ours_kind != np.array(kinds)[node]).sum())}
    out_nodes = {"theirs": N, "of_one_declaration": int((per == 1).sum()), "largest": int(per.max()),
                 "without_a_declaration": int((per == 0).sum())}

    # --- the references, as sets of (node, node)
    src = np.repeat(np.arange(n), cnt)
    ours_key = np.unique(node[src] * SHIFT + node[tgt])
    tsrc = np.repeat(np.arange(N), np.diff(toff))
    theirs_all = tsrc * SHIFT + tedges
    theirs_key = np.unique(theirs_all)
    out_refs = {"ours": n_refs, "ours_by_node": len(ours_key), "theirs_written": len(theirs_all),
                "theirs_distinct": len(theirs_key),
                "only_ours": len(np.setdiff1d(ours_key, theirs_key, assume_unique=True)),
                "only_theirs": len(np.setdiff1d(theirs_key, ours_key, assume_unique=True)),
                "within_a_node": int(((ours_key >> 32) == (ours_key & (SHIFT - 1))).sum())}

    # --- the statement references, for the nodes of one declaration
    is_type = np.zeros(n_refs, dtype=bool)
    is_type[uses.expand(ro[:-1], nt)] = True
    keep = is_type & (per[node] == 1)[src]
    ours_t = np.unique(node[src[keep]] * SHIFT + node[tgt[keep]])
    del src, is_type, keep
    keep = ((np.arange(len(tedges)) - toff[tsrc]) < tnt[tsrc]) & (per == 1)[tsrc]
    theirs_t = np.unique(theirs_all[keep])
    del keep, tsrc, theirs_all
    out_stmt = {"nodes": out_nodes["of_one_declaration"], "ours": len(ours_t), "theirs": len(theirs_t),
                "only_ours": len(np.setdiff1d(ours_t, theirs_t, assume_unique=True)),
                "only_theirs": len(np.setdiff1d(theirs_t, ours_t, assume_unique=True))}

    # --- what lies under each theorem, four ways
    comparator = json.loads((pathlib.Path(checkout) / "comparator.json").read_text(encoding="utf-8"))
    idx = {nm: i for i, nm in enumerate(names)}
    ths = [t for t in comparator["theorem_names"] if t.startswith(uses.NS + ".")]
    printed = dict(re.findall(rf"^{uses.NS}\.(\S+) closure=(\d+)", report, flags=re.M))
    woff, wadj = csr(ours_key, N)
    out_t, only_whole = [], {}
    for t in ths:
        d, short = idx[t], t[len(uses.NS) + 1:]
        if short not in printed:
            sys.exit(f"crosscheck: their report prints no closure for {t}")
        c = uses.closure([d], ro, tgt, n)
        by_decl = np.zeros(N, dtype=bool)
        by_decl[node[c]] = True
        whole = uses.closure([node[d]], woff, wadj, N)
        on_theirs = uses.closure([node[d]], toff, tedges, N)
        if (by_decl & ~whole).any():
            sys.exit(f"crosscheck: under {t}, a node reached by declarations is not reached whole")
        for k in np.flatnonzero(whole & ~by_decl):
            only_whole.setdefault(first[k], []).append(short)
        out_t.append({"name": short, "declarations": int(c.sum()), "nodes": int(by_decl.sum()),
                      "whole": int(whole.sum()), "theirs": int(on_theirs.sum()), "report": int(printed[short])})
    out = {
        "export": m, "theirs": theirs, "names": out_names, "nodes": out_nodes, "references": out_refs,
        "statement_references": out_stmt,
        "axioms": {"ours": sorted(names[j] for j in np.flatnonzero(dkind == 3)),
                   "theirs": sorted(first[k] for k in range(N) if kinds[k] == "A")},
        "theorems": out_t,
        "only_whole": dict(sorted(only_whole.items())),
    }
    sys.stdout.write(json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:5])
