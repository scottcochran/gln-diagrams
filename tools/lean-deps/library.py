#!/usr/bin/env python3
"""Write diagrams/src/lean-library.json: where the library's part of a statement is, in the library's sources.

    uv run --no-project --python 3.12 --with numpy python tools/lean-deps/library.py \\
        INDEX DECLARED CHECKOUT GATES LIBDIR > OUT

INDEX, DECLARED and CHECKOUT are gates.py's; GATES is the lean-gates.json it wrote. LIBDIR holds one git checkout
for each package of CHECKOUT/lake-manifest.json, under the package's name and at the revision the manifest gives,
and `lean4`, the Lean sources at the tag CHECKOUT/lean-toolchain names. The tool stops if a checkout is at another
revision. Nothing is built: the sources are read as text.

For each first gate of GATES, the library's declarations needed to state it (gates.py's `to state`) are looked for
in those sources, each by the first of these that finds it:

  line      a line declares the name: at column 0, after attributes and modifiers, a declaration keyword and then
            the name, prefixed by the namespaces open at that line (declared.py's rule, with the line kept). When
            several lines declare a name, the first file in path order, and `several` is counted.
  private   the name is `_private.<module>.0.<rest>` and <module> is a file of a package: that file, and the line
            that declares <rest> there if one does.
  owner     a proper prefix of the name is declared on a line: the longest such prefix, and its line. This is where
            a structure's fields and projections, a constructor, a recursor, a generated equation or proof are.
            Only the directories of a package that hold its library are read (ROOTS), not its tests.
  additive  the name is none of the above and is an additive spelling (additive(), a short table of word pairs:
            Mathlib's own table is longer) of a name, or of a name with a proper prefix, declared on a line that has
            the attribute `to_additive` on it or within six lines above: that line.
  project   nothing found, and the first part of the name is the first part of a name the project declares and of
            no name the library declares: the export's rule (uses.py) took a declaration of the project for the
            library's, as it does for a proof Lean generated under an instance of the project it named itself.
  none      nothing found.

An instance with no name is declared by its line under the name instance_name() works out (`inst` and the words of
its type); a name Lean made otherwise is not found by `line`.

The rule is lexical. It does not know `open`, `export`, `alias` targets beyond the name they declare, macros that
declare, or names made by other attributes; what it places under `owner` is placed by name alone. `direct` and
`step` are gates.py's. For a declaration found by `line` or `private` with a line, the file's text is kept: the
doc comment that ends just above it, and the declaration to the end of its statement (to `:=`, `where` or a line
starting `|`, at most STATEMENT lines), for the direct ones only.

Also recorded: the revision of each package, the commit of the Lean tag, and the commit `git ls-remote` gives for
the tag of mathlib4 named like the toolchain (the page says the library is built against that tag).
"""
import collections
import json
import pathlib
import re
import subprocess
import sys

import numpy as np

import uses

THM = uses.KINDS.index("thm")
ROOTS = {"mathlib": ["Mathlib/"], "batteries": ["Batteries/"], "aesop": ["Aesop/"], "Qq": ["Qq/"],
         "proofwidgets": ["ProofWidgets/"], "plausible": ["Plausible/"], "importGraph": ["ImportGraph/"],
         "LeanSearchClient": ["LeanSearchClient/"], "Cli": ["Cli/"], "lean4": ["src/Init/", "src/Std/", "src/Lean/"]}
STATEMENT = 12
DOC = 900
KEYWORDS = ["def", "abbrev", "theorem", "lemma", "structure", "class", "inductive", "instance", "opaque", "axiom",
            "alias", "irreducible_def", "class abbrev", "class inductive", "notation3", "unif_hint"]
MODS = r"(?:(?:private|protected|noncomputable|unsafe|partial|nonrec|scoped|local|public|meta|@\[[^\]]*\])\s+)*"
DECL = re.compile(r"(?:@\[[^\]]*\]\s*)*" + MODS + r"(class abbrev|class inductive|"
                  + "|".join(k for k in KEYWORDS if " " not in k) + r")\b[ \t]*(?:\(priority[^)]*\)[ \t]*)?"
                  r"([^\s:({\[]+)?")
ADD_NAMED = re.compile(r"to_additive(?:\s+\((?:attr|reorder|relevant_arg)[^)]*\))*\s+(?:existing\s+)?"
                       r"([A-Za-z_][\w.'!?₀-₉]*)")
ADDITIVE = [("Mul", "Add"), ("mul", "add"), ("One", "Zero"), ("one", "zero"), ("Inv", "Neg"), ("inv", "neg"),
            ("Div", "Sub"), ("div", "sub"), ("Prod", "Sum"), ("prod", "sum"), ("Pow", "SMul"), ("pow", "nsmul"),
            ("Monoid", "AddMonoid"), ("Group", "AddGroup"), ("Semigroup", "AddSemigroup"), ("Magma", "AddMagma"),
            ("Subgroup", "AddSubgroup"), ("Submonoid", "AddSubmonoid"), ("Units", "AddUnits"),
            ("Multiplicative", "Additive"), ("SMul", "VAdd"), ("smul", "vadd")]


INST = re.compile(r"(?:@\[[^\]]*\]\s*)*" + MODS + r"instance\b[ \t]*(?:\(priority[^)]*\)[ \t]*)?(.*)$")
WORD = re.compile(r"[A-Za-z_][\w'.]*")


def instance_name(rest):
    """The name Lean gives an instance with none, when it is `inst` and then the words of the class and its
    arguments in order: the text after the binders, to `:=` or `where`, its identifiers by their last part,
    capitalised. None when the line names the instance or has no colon."""
    depth, k = 0, 0
    while k < len(rest):                               # skip binders to the colon at depth 0
        ch = rest[k]
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == ":" and depth == 0 and rest[k:k + 2] != ":=":
            break
        elif depth == 0 and not ch.isspace():
            return None
        k += 1
    else:
        return None
    body = re.split(r":=|\bwhere\b", rest[k + 1:])[0]
    words = [w.split(".")[-1] for w in WORD.findall(body)]
    return "inst" + "".join(w[:1].upper() + w[1:] for w in words) if words else None


def scan(text):
    """[(name, line number, keyword, whether `to_additive` is on the line or within six lines above)] for the
    lines of a file that declare a name; an instance with no name is given by instance_name."""
    scopes, out = [], []
    last_add = -99
    for no, line in enumerate(text.split("\n"), 1):
        if line.startswith("namespace "):
            scopes.append(line.split()[1])
            continue
        if line.startswith(("section", "noncomputable section", "public section", "public noncomputable section",
                            "mutual")):
            scopes.append(None)
            continue
        if line.startswith("end") and (len(line) == 3 or line[3] in " \t"):
            if scopes:
                scopes.pop()
            continue
        if "to_additive" in line:
            last_add = no
        if not line or line[0] in " \t-/":
            continue
        d = DECL.match(line)
        if not d:
            continue
        name, kw = d.group(2), d.group(1)
        if kw == "instance":
            i = INST.match(line)
            guess = instance_name(i.group(1)) if i else None
            if guess:
                name, kw = guess, "instance, named by Lean"
        if name:
            ns = [x for x in scopes if x]
            full = name[7:] if name.startswith("_root_.") else ".".join(ns + [name])
            out.append((full, no, kw, no - last_add <= 6))
    return out


def lower(w):
    return w[:1].lower() + w[1:]


def additive(name):
    """Multiplicative spellings an additive name may be made from by `to_additive`: the word pairs of ADDITIVE
    put back, and the word `add` taken out, in the last part of the name or in all of it."""
    def forms(t):
        out = {t}
        for mul, addw in ADDITIVE:
            out |= {x.replace(addw, mul) for x in list(out) if addw in x}
        out |= {x.replace("Add", "") for x in list(out)} | {lower(x[3:]) for x in list(out) if x.startswith("add")}
        out |= {x.replace("Add", "Mul") for x in list(out)} | {x.replace("add", "mul") for x in list(out)}
        out |= {x.replace("SubNeg", "DivInv").replace("subNeg", "divInv") for x in list(out)}
        return out - {""}
    parts = name.split(".")
    cands = {".".join(parts[:-1] + [f]) for f in forms(parts[-1])} | forms(name)
    return sorted(cands - {name})


def statement(lines, no):
    doc = None
    k = no - 2
    while k >= 0 and (lines[k].startswith("@[") or lines[k].strip() == ""):
        if lines[k].strip() == "":
            break
        k -= 1
    if k >= 0 and lines[k].rstrip().endswith("-/"):
        j = k
        while j >= 0 and "/--" not in lines[j]:
            j -= 1
        if j >= 0:
            doc = " ".join(" ".join(lines[j:k + 1]).split())
            doc = doc[doc.index("/--") + 3:].rstrip("/").rstrip("-").strip()
            if len(doc) > DOC:
                doc = doc[:DOC].rsplit(" ", 1)[0] + " …"
    out = []
    for ln in lines[no - 1:no - 1 + STATEMENT]:
        if out and (not ln.strip() or ln.lstrip().startswith("|") or not ln[0].isspace()):
            break
        out.append(ln.rstrip())
        if ":=" in ln or ln.rstrip().endswith(" where") or ln.rstrip().endswith(" by"):
            break
    return doc, out


def main(index, declared, checkout, gates, libdir):
    checkout, libdir = pathlib.Path(checkout), pathlib.Path(libdir)
    G = uses.graph(index, declared, str(checkout))
    n, names, dkind, nt, adj, off, project, is_type = (G[k] for k in ("n", "names", "dkind", "nt", "adj", "off",
                                                                         "project", "is_type"))
    idx = {nm: i for i, nm in enumerate(names)}
    GA = json.loads(pathlib.Path(gates).read_text(encoding="utf-8"))
    if GA["declared_at"] != G["commit"]:
        sys.exit("library: GATES and DECLARED were read at different commits")

    def git(d, *a):
        return subprocess.run(["git", "-C", str(d), *a], capture_output=True, check=True).stdout.decode().strip()

    manifest = json.loads((checkout / "lake-manifest.json").read_text())
    toolchain = (checkout / "lean-toolchain").read_text().strip()
    tag = toolchain.split(":")[1]
    sources = {}
    for p in manifest["packages"]:
        head = git(libdir / p["name"], "rev-parse", "HEAD")
        if head != p["rev"]:
            sys.exit(f"library: {libdir / p['name']} is at {head}, lake-manifest.json pins {p['rev']}")
        sources[p["name"]] = {"url": p["url"], "rev": p["rev"], "root": ""}
    lean = git(libdir / "lean4", "rev-parse", "HEAD")
    if git(libdir / "lean4", "ls-remote", "origin", "refs/tags/" + tag).split()[0] != lean:
        sys.exit(f"library: {libdir / 'lean4'} is not at the tag {tag}")
    sources["lean4"] = {"url": "https://github.com/leanprover/lean4", "rev": lean, "root": "src/"}
    mathlib_tag = git(libdir / "mathlib", "ls-remote", "origin", "refs/tags/" + tag).split()

    at, addat, files, text = collections.defaultdict(list), collections.defaultdict(list), {}, {}
    for pkg in sorted(sources):
        root = sources[pkg]["root"]
        for f in sorted(git(libdir / pkg, "ls-files", root + "*.lean").split("\n")):
            if not f.startswith(tuple(ROOTS[pkg])):       # the package's library, not its tests or scripts
                continue
            t = (libdir / pkg / f).read_text(encoding="utf-8", errors="replace")
            mod = f[len(root):-5].replace("/", ".")
            files[mod] = (pkg, f)
            for nm, no, kw, add in scan(t):
                at[nm].append((pkg, f, no, kw))
                if add:
                    addat[nm].append((pkg, f, no, kw))
        print(f"library: scanned {pkg}", file=sys.stderr)

    theirs = {nm.split(".")[0] for nm in at}
    ours = {ln.split(".")[0] for ln in pathlib.Path(declared).read_text(encoding="utf-8").split("\n") if ln}

    def lines_of(pkg, f):
        if (pkg, f) not in text:
            text[pkg, f] = (libdir / pkg / f).read_text(encoding="utf-8", errors="replace").split("\n")
        return text[pkg, f]

    def find(nm):
        """(how, package, file, line or None, keyword or None, several)"""
        if nm in at:
            p, f, no, kw = at[nm][0]
            return "line", p, f, no, kw, len(at[nm]) > 1
        parts = nm.split(".")
        if parts[0] == "_private" and "0" in parts:
            k = parts.index("0")
            mod = ".".join(parts[1:k])
            if mod in files:
                p, f = files[mod]
                rest = ".".join(parts[k + 1:])
                for q in range(len(parts) - k - 1, 0, -1):
                    hit = [h for h in at.get(".".join(parts[k + 1:k + 1 + q]), []) if h[:2] == (p, f)]
                    if hit:
                        return "private", p, f, hit[0][2], hit[0][3], False
                return "private", p, f, None, None, False
        for k in range(len(parts) - 1, 0, -1):
            pre = ".".join(parts[:k])
            if pre in at:
                p, f, no, kw = at[pre][0]
                return "owner", p, f, no, kw, len(at[pre]) > 1
        for cand in additive(nm):                      # a line with to_additive that declares the other spelling
            cp = cand.split(".")
            for k in range(len(cp), 0, -1):
                hit = addat.get(".".join(cp[:k]))
                if hit:
                    p, f, no, kw = hit[0]
                    return "additive", p, f, no, kw, len(hit) > 1
        if parts[0] in ours and parts[0] not in theirs:
            return "project", None, None, None, None, False
        return "none", None, None, None, None, False

    src = np.repeat(np.arange(n, dtype=np.int32), np.diff(off))
    keep = is_type | (dkind[src] != THM)
    del src
    sadj = adj[keep]
    soff = np.concatenate([[0], np.cumsum(np.bincount(np.repeat(np.arange(n), np.diff(off))[keep], minlength=n))])
    del keep

    decls, out = {}, {}
    for gate in GA["first_gates"]:
        i = idx[gate]
        dist = np.full(n, -1, dtype=np.int64)
        frontier, d = np.unique(adj[off[i]:off[i] + nt[i]]), 1
        dist[frontier] = 1
        while frontier.size:
            nxt = np.unique(sadj[uses.expand(soff[frontier], soff[frontier + 1] - soff[frontier])])
            nxt = nxt[dist[nxt] < 0]
            d += 1
            dist[nxt] = d
            frontier = nxt
        inside = dist > 0
        mine = np.flatnonzero(inside & project)
        lib = np.flatnonzero(inside & ~project)
        direct = set()
        for u in [i] + [int(j) for j in mine]:
            refs = np.unique(adj[off[u]:off[u] + nt[u]] if u == i else sadj[soff[u]:soff[u + 1]])
            direct.update(int(j) for j in refs[~project[refs]])
        if lib.size != GA["gates"][gate]["library"]["all"] or len(direct) != GA["gates"][gate]["library"]["direct"]:
            sys.exit(f"library: {gate}: {lib.size} and {len(direct)} direct, GATES says otherwise")
        how, pkgs, dirs, several, kinds = (collections.Counter() for _ in range(5))
        rows = []
        for j in lib:
            j = int(j)
            nm = names[j]
            h, p, f, no, kw, sev = find(nm)
            how[h] += 1
            several[h] += sev
            kinds[uses.KINDS[dkind[j]]] += 1
            if p:
                rel = f[len(sources[p]["root"]):]
                pkgs[p] += 1
                dirs[p + ":" + "/".join(rel.split("/")[:2]).removesuffix(".lean")] += 1
            if j in direct:
                rows.append(nm)
                if nm not in decls:
                    rec = {"kind": uses.KINDS[dkind[j]], "how": h, "package": p, "file": f, "line": no,
                           "keyword": kw, "several": sev}
                    if h in ("line", "private") and no:
                        rec["doc"], rec["text"] = statement(lines_of(p, f), no)
                    decls[nm] = rec
        out[gate] = {"all": int(lib.size), "how": dict(sorted(how.items())), "several": dict(sorted(several.items())),
                     "by_kind": dict(sorted(kinds.items())),
                     "by_package": dict(sorted(pkgs.items(), key=lambda e: (-e[1], e[0]))),
                     "by_directory": dict(sorted(dirs.items(), key=lambda e: (-e[1], e[0]))),
                     "direct": sorted(rows, key=lambda nm: (int(dist[idx[nm]]), nm)),
                     "steps": {nm: int(dist[idx[nm]]) for nm in sorted(rows)}}
        print(f"library: {gate} {dict(how)}", file=sys.stderr)

    doc = {"export": GA["export"], "declared_at": G["commit"], "toolchain": toolchain, "sources": sources,
           "mathlib_tag": {"tag": tag, "commit": mathlib_tag[0] if mathlib_tag else None},
           "first_gates": GA["first_gates"], "gates": out, "declarations": dict(sorted(decls.items()))}
    sys.stdout.write(json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:6])
