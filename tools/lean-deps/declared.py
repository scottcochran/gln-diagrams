#!/usr/bin/env python3
"""Write the names the gln sources declare, read as text: one per line, sorted.

    python3 tools/lean-deps/declared.py CHECKOUT OUT.txt [WHERE.tsv]

With WHERE.tsv it also writes, for each name, the files that declare it (name, then the files, tab-separated), for
trace.py to say where a declaration is.

The rule is gln.read_challenge's, applied to every Lean file git tracks, the challenge file apart: a line at column
0 that starts, after attributes and modifiers, with a declaration keyword declares the next word, prefixed by the
namespaces open at that line. Here instances are named too when they have a name. It is used only to tell the
library's declarations from the project's in the export (uses.py), where a name counts if it or a prefix of it is
declared; a name this rule gets wrong matches nothing there. Standard library only.
"""
import pathlib
import re
import subprocess
import sys

KEYWORDS = ["def", "abbrev", "theorem", "lemma", "structure", "class", "inductive", "instance", "opaque", "axiom"]
DECL = re.compile(rb"(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|unsafe|partial|nonrec|scoped|local)\s+)*"
                  rb"(" + "|".join(KEYWORDS).encode() + rb")\b[ \t]*(?:\(priority[^)]*\)[ \t]*)?([^\s:({\[]+)?")
LINE = re.compile(rb"^(?:namespace[ \t]+(\S+).*|((?:noncomputable[ \t]+)?section\b).*|(end\b).*|(.*))$", re.M)


def names_of(data):
    scopes, out = [], set()
    for m in LINE.finditer(data):
        if m.group(1):
            scopes.append(m.group(1))
        elif m.group(2):
            scopes.append(None)
        elif m.group(3):
            if scopes:
                scopes.pop()
        else:
            d = DECL.match(m.group(4))
            if d and d.group(2):
                name = d.group(2)
                if name.startswith(b"_root_."):
                    out.add(name[7:])
                else:
                    out.add(b".".join([s for s in scopes if s] + [name]))
    return out


def main(root, dest, where=None):
    root = pathlib.Path(root)
    files = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "*.lean"], capture_output=True, check=True)
    commit = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, check=True)
    names, at = set(), {}
    for f in sorted(files.stdout.split(b"\0")):
        if f and f != b"Challenge.lean":
            found = names_of((root / f.decode()).read_bytes())
            names |= found
            if where:
                for nm in found:
                    at.setdefault(nm, []).append(f)
    if where:
        pathlib.Path(where).write_bytes(b"# " + commit.stdout
                                        + b"".join(nm + b"\t" + b"\t".join(at[nm]) + b"\n" for nm in sorted(at)))
    pathlib.Path(dest).write_bytes(b"# " + commit.stdout + b"\n".join(sorted(names)) + b"\n")
    print(f"declared: {len(names)} names at {commit.stdout.decode().strip()}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
