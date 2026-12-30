#!/usr/bin/env python3
"""Read every Lean file of the gln checkout and write diagrams/src/gln-tree.json: the library's size and imports.

The library has more than a hundred thousand files, too many to read at every build, so this tool reads them once
at a commit and the build pins the result by its hash (TREE_SHA256 in diagrams/src/gln.py) and by that commit.
It counts text and follows `import` lines; nothing is elaborated or built.

    python3 tools/scan-tree.py [CHECKOUT]            # report whether the committed file still holds
    python3 tools/scan-tree.py [CHECKOUT] --update   # write diagrams/src/gln-tree.json

What it records, with the rule for each:
  files, lines   the .lean files git tracks at HEAD, the challenge file apart; a line is a newline, plus one for
                 a last line without one. `areas` is the same per top-level directory.
  imports        each `import M` line (with any of the modifiers public, meta, private, all) of a file is an edge
                 to M. An edge whose target is no file of the library is an external import, counted by the
                 target's first component. `matrix[a][b]` counts the edges from files of area a to files of b.
  reach          the files the solution module (comparator.json's solution_module) imports, directly or through
                 other files, itself included, per area.
  depth          the longest chain of imports below the solution module, counted in files.
  fan_in         the ten files most often imported, by count then name.
  roots          the files no other file of the library imports.
Standard library only.
"""
import collections
import hashlib
import json
import pathlib
import re
import subprocess
import sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "diagrams" / "src" / "gln-tree.json"
IMPORT = re.compile(rb"^(?:(?:public|meta|private) )*import (?:all )?(\S+)", re.M)
CHALLENGE = "Challenge.lean"


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout.decode("utf-8")


def scan(root):
    if git(root, "status", "--porcelain", "--untracked-files=no").strip():
        sys.exit(f"scan-tree: {root} has uncommitted changes to tracked files; the scan must be of a commit")
    commit = git(root, "rev-parse", "HEAD").strip()
    files = sorted(f for f in git(root, "ls-files", "-z", "*.lean").split("\0") if f)
    solution = json.loads((root / "comparator.json").read_text(encoding="utf-8"))["solution_module"]
    areas = collections.defaultdict(lambda: {"files": 0, "lines": 0})
    edges, n_lines, challenge_lines, no_newline = {}, 0, None, 0
    for f in files:
        b = (root / f).read_bytes()
        n = b.count(b"\n") + (1 if b and not b.endswith(b"\n") else 0)
        no_newline += 1 if b and not b.endswith(b"\n") else 0
        if f == CHALLENGE:
            challenge_lines = n
            continue
        a = areas[f.split("/")[0]]
        a["files"] += 1
        a["lines"] += n
        n_lines += n
        edges[f[:-5].replace("/", ".")] = sorted({m.decode("utf-8") for m in IMPORT.findall(b)})
    names = sorted(areas)
    matrix = {a: {b: 0 for b in names} for a in names}
    external, fan_in, n_edges = collections.Counter(), collections.Counter(), 0
    for m in sorted(edges):
        for u in edges[m]:
            n_edges += 1
            if u in edges:
                matrix[m.split(".")[0]][u.split(".")[0]] += 1
                fan_in[u] += 1
            else:
                external[u.split(".")[0]] += 1
    if solution not in edges:
        sys.exit(f"scan-tree: the solution module {solution} is no file of the library")
    # reach and depth, without recursion: a post-order walk from the solution module
    depth, stack = {}, [(solution, iter(edges[solution]))]
    on_path = {solution}
    while stack:
        m, it = stack[-1]
        for u in it:
            if u not in edges or u in depth:
                continue
            if u in on_path:
                sys.exit(f"scan-tree: import cycle through {u}")
            on_path.add(u)
            stack.append((u, iter(edges[u])))
            break
        else:
            depth[m] = 1 + max((depth[u] for u in edges[m] if u in edges), default=0)
            on_path.discard(m)
            stack.pop()
    reach = collections.Counter(m.split(".")[0] for m in depth)
    roots = sorted(m for m in edges if m not in fan_in)
    return {
        "commit": commit, "solution_module": solution,
        "files": len(edges), "lines": n_lines, "files_without_final_newline": no_newline,
        "challenge_lines": challenge_lines,
        "areas": {a: dict(areas[a]) for a in names},
        "import_edges": n_edges, "external": dict(sorted(external.items())), "matrix": matrix,
        "reach": {"files": len(depth), "areas": {a: reach.get(a, 0) for a in names}},
        "depth": depth[solution],
        "fan_in": [[m, n] for m, n in sorted(fan_in.items(), key=lambda kv: (-kv[1], kv[0]))[:10]],
        "roots": roots,
    }


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    root = pathlib.Path(args[0] if args else OUT.parents[3] / "gln").resolve()
    new = json.dumps(scan(root), indent=1, ensure_ascii=False, sort_keys=True) + "\n"
    digest = hashlib.sha256(new.encode("utf-8")).hexdigest()
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    if new == old:
        print(f"scan-tree: unchanged ({digest})")
        return 0
    if "--update" in argv:
        OUT.write_text(new, encoding="utf-8")
        print(f"scan-tree: wrote {OUT.name}; set TREE_SHA256 in diagrams/src/gln.py to\n  {digest}")
        return 0
    print("scan-tree: the checkout no longer gives what diagrams/src/gln-tree.json records; run with --update")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
