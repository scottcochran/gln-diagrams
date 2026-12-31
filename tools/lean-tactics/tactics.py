#!/usr/bin/env python3
"""Write diagrams/src/lean-tactics.json: the tactic words written in the Lean sources of gln, counted as text.

    python3 tools/lean-tactics/tactics.py --script COUNT_TACTICS_PY --library LIB_DIR [--checkout ../gln] [--out FILE]

No Lean is built. COUNT_TACTICS_PY is `scripts/count-tactics.py` of the proof-posters plugin's reading-tactics
skill: its three functions `blank`, `declarations` and `steps` are the rule (its docstring states it, with the
cases it misreads), and its `RULE` number and its SHA-256 are recorded. This tool runs them over every `.lean`
file git tracks in the checkout and adds up what they give: by family of words (families.toml beside this file,
the skill's file with this repository's additions), by top-level directory, by kind of declaration, by steps per
declaration; the declarations with the most steps; every step of the families `trust` and `left-in` with its
line; every file that holds the token `sorry`; and the 29 theorems of `Results`.

Where a word is declared (`origin`). A second lexical rule, this tool's own. A declaration of syntax is a line
that opens, after attributes and `scoped local private public meta`, with `syntax`, `macro` or `elab`, and whose
first atom, after any `(name := …)`-like groups and an `x:` binder, is the word in quotes (a `&` before the quote
and one space inside it allowed). Its category is the word after the last ` : ` before `=>` (macro, elab), or at
the end of the declaration's lines (syntax; lines indented under it continue it). A word's origin is the first
such declaration of category `tactic`, or failing one of category `conv`: in LIB_DIR's packages in the order
lean4, batteries, mathlib, then the others by name, each read only under its library directories (ROOTS) and in
path order; then in the checkout, `Challenge.lean` last. A word with none has origin null: a parser Lean builds in, a word whose `!` or
`?` is an atom of its own, a syntax declared some other way. The rule does not know which declaration is in
scope where the word is written, so a word declared twice is given to the first.

The family `project` is checked both ways: its words are exactly the counted words whose origin is the checkout.
A word of the checkout that is also the library's is the library's.

Stops with ERROR when the checkout is not clean or a file is not UTF-8, when a package of LIB_DIR is missing, or
when the family `project` and the origins disagree. Standard library only, Python 3.12+. Byte-deterministic.
"""
import collections
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
NS = "Results"
RESULT_FILES = ["Results/Main.lean", "Results/Definitions.lean", "Results/Beyond.lean"]
CHALLENGE = "Challenge.lean"
ROOTS = {"mathlib": ["Mathlib/"], "batteries": ["Batteries/"], "aesop": ["Aesop/"], "Qq": ["Qq/"],
         "proofwidgets": ["ProofWidgets/"], "plausible": ["Plausible/"], "importGraph": ["ImportGraph/"],
         "LeanSearchClient": ["LeanSearchClient/"], "Cli": ["Cli/"], "lean4": ["src/Init/", "src/Std/", "src/Lean/"]}
ORDER = ["lean4", "batteries", "mathlib"]
BUCKETS = [1, 2, 5, 10, 20, 50, 100, 200, 500]      # a declaration with n steps is in the first bucket with n <= b
HEAVIEST = 24
TOP_UNCLASSIFIED = 48
TOP_ATTRIBUTES = 16
HEADW = r"[A-Za-z_][A-Za-z0-9_]*['?!]*"
SYNTAX = re.compile(r"^[ \t]*(?:@\[[^\]\n]*\][ \t\n]*)?(?:(?:scoped|local|private|public|meta)[ \t]+)*"
                    r"(syntax|macro|elab)\b((?:[ \t]*\([^)\n]*\))*)[ \t]*(?:[A-Za-z_][A-Za-z0-9_]*:)?&?\"("
                    + HEADW + r")[ ]?\"", re.M)
SORRY = re.compile(r"(?<![A-Za-z0-9_'.])sorry(?![A-Za-z0-9_'?!])")


def die(msg):
    sys.exit("ERROR tactics: " + msg)


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if r.returncode != 0:
        die(f"git {' '.join(args)} in {root}: {r.stderr.strip()}")
    return r.stdout


def category(kind, tail):
    """The syntax category a declaration of `kind` gives, read from the text after its first atom."""
    if kind == "syntax":
        lines = tail.split("\n")
        keep = [lines[0]]
        for ln in lines[1:]:
            if not ln.strip() or not ln[0] in " \t":
                break
            keep.append(ln)
        m = re.search(r":\s*([A-Za-z_.]+)\s*$", " ".join(keep))
        return m.group(1) if m else None
    end = tail.find("=>")
    if end < 0:
        return None
    m = re.findall(r"\s:\s*([A-Za-z_.]+)\s*$", tail[:end])
    return m[-1] if m else None


def syntaxes(path, text):
    """(word, line, kind, category) of each declaration of syntax in `text` whose first atom is a word."""
    out = []
    if '"' not in text:
        return out
    for m in SYNTAX.finditer(text):
        start = m.start(1)
        out.append((m.group(3), text.count("\n", 0, start) + 1, m.group(1), category(m.group(1), text[m.end(): m.end() + 2000])))
    return out


def origins_of(files):
    """word -> (path, line, kind) of the first declaration of tactic or conv syntax, files in the order given."""
    found, conv, declared = {}, {}, collections.Counter()
    for rel, text in files:
        for word, line, kind, cat in syntaxes(rel, text):
            if cat in ("tactic", "conv"):
                declared[word] += 1
                (found if cat == "tactic" else conv).setdefault(word, (rel, line, kind))
    return conv | found, declared


def step_lines(body, first_line, word):
    """The lines of a declaration on which `word` stands as a word of its own (blanked text)."""
    pat = re.compile(r"(?<![A-Za-z0-9_'.?!])" + re.escape(word) + r"(?![A-Za-z0-9_'?!])")
    return [first_line + i for i, ln in enumerate(body.split("\n")) if pat.search(ln)]


def main(argv):
    opts, i = {"--checkout": str(REPO.parent / "gln"), "--out": str(REPO / "diagrams/src/lean-tactics.json")}, 0
    while i < len(argv):
        if argv[i] in ("--script", "--library", "--checkout", "--out") and i + 1 < len(argv):
            opts[argv[i]] = argv[i + 1]
            i += 2
        else:
            die(f"unknown or incomplete option {argv[i]}")
    if "--script" not in opts or "--library" not in opts:
        die("--script COUNT_TACTICS_PY and --library LIB_DIR are needed")
    script = pathlib.Path(opts["--script"]).resolve()
    spec = importlib.util.spec_from_file_location("count_tactics", script)
    ct = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ct)
    fam_path = HERE / "families.toml"
    data, family = ct.load_families(fam_path)
    combinators = set(data["families"]["combinators"]["tactics"])
    ignore = set(data["ignore"]["words"])

    root = pathlib.Path(opts["--checkout"]).resolve()
    commit = git(root, "rev-parse", "HEAD").strip()
    if git(root, "status", "--porcelain", "--", "*.lean").strip():
        die(f"a .lean file of {root} differs from {commit} or is untracked")
    paths = sorted(p for p in git(root, "ls-files", "-z", "--", "*.lean").split("\0") if p)

    # ---- the library's declarations of syntax
    lib = pathlib.Path(opts["--library"]).resolve()
    sources, lib_files = {}, []
    for pkg in ORDER + sorted(k for k in ROOTS if k not in ORDER):
        if not (lib / pkg).is_dir():
            die(f"{lib / pkg} is missing: fetch the library (tools/lean-deps/README.md)")
        sources[pkg] = git(lib / pkg, "rev-parse", "HEAD").strip()
        for sub in ROOTS[pkg]:
            for p in sorted((lib / pkg / sub).rglob("*.lean")):
                lib_files.append((f"{pkg}:{p.relative_to(lib / pkg).as_posix()}", p.read_text(encoding="utf-8")))
    lib_origin, _ = origins_of(lib_files)

    # ---- the count
    words, using, attributes = collections.Counter(), collections.Counter(), collections.Counter()
    areas = collections.defaultdict(lambda: {"files": 0, "declarations": 0, "with_by": 0, "steps": 0,
                                             "words": collections.Counter()})
    kinds = collections.defaultdict(lambda: {"declarations": 0, "with_by": 0, "steps": 0})
    hist = [{"up_to": b, "declarations": 0, "steps": 0} for b in BUCKETS] + [{"up_to": None, "declarations": 0, "steps": 0}]
    no_steps, heavy, findings, sorry_files, results, gln_files, digest = 0, [], [], {}, {}, [], hashlib.sha256()
    n_sorry = 0
    for rel in paths:
        raw = (root / rel).read_bytes()
        digest.update(f"{hashlib.sha256(raw).hexdigest()}  {rel}\n".encode())
        try:
            src = raw.decode("utf-8")
        except UnicodeDecodeError as e:
            die(f"{rel} is not UTF-8 ({e})")
        gln_files.append((rel, src))
        text = ct.blank(src)
        n = len(SORRY.findall(text))
        if n:
            sorry_files[rel] = n
            n_sorry += n
        for m in ct.ATTRIBUTE.finditer(text):
            for part in m.group(1).split(","):
                w = [x for x in part.split() if x not in ("local", "scoped")]
                if w:
                    attributes[w[0]] += 1
        area = areas[rel.split("/")[0] if "/" in rel else rel]
        area["files"] += 1
        for kind, name, line, body in ct.declarations(text):
            heads, has_by = ct.steps(body, family, combinators, ignore)
            c = collections.Counter(heads)
            for tgt in (area, kinds[kind]):
                tgt["declarations"] += 1
                tgt["with_by"] += has_by
                tgt["steps"] += len(heads)
            area["words"].update(c)
            words.update(c)
            using.update(c.keys())
            if has_by and not heads:
                no_steps += 1
            if heads:
                b = next((h for h in hist if h["up_to"] is not None and len(heads) <= h["up_to"]), hist[-1])
                b["declarations"] += 1
                b["steps"] += len(heads)
                heavy.append((-len(heads), rel, line, name, kind, c))
                heavy.sort()
                del heavy[HEAVIEST:]
                for w in c:
                    if family.get(w) in ("trust", "left-in"):
                        findings.append({"family": family[w], "word": w, "file": rel, "declaration": name,
                                         "declared_line": line, "lines": step_lines(body, line, w), "steps": c[w]})
            if rel in RESULT_FILES and name.startswith(NS + ".") and kind in ("theorem", "lemma"):
                results[name[len(NS) + 1:]] = {"file": rel, "line": line, "by": has_by, "steps": dict(sorted(c.items()))}

    gln_files.sort(key=lambda fv: (fv[0] == CHALLENGE, fv[0]))
    gln_origin, gln_declared = origins_of(gln_files)

    def origin(w):
        if w in lib_origin:
            f, line, kind = lib_origin[w]
            pkg, path = f.split(":", 1)
            return {"where": pkg, "file": path, "line": line, "by": kind}
        if w in gln_origin:
            f, line, kind = gln_origin[w]
            return {"where": "project", "file": f, "line": line, "by": kind}
        return None

    mine = sorted(w for w in words if w not in lib_origin and w in gln_origin)
    listed = sorted(data["families"]["project"]["tactics"])
    if mine != [w for w in listed if w in words] or [w for w in listed if origin(w) is None or origin(w)["where"] != "project"]:
        die("the family `project` of families.toml and the origins disagree.\n  counted, declared by the checkout "
            f"alone, not in the family: {sorted(set(mine) - set(listed))}\n  in the family, not declared by the "
            f"checkout alone: {sorted(w for w in listed if origin(w) is None or origin(w)['where'] != 'project')}")

    fam_steps, fam_words = collections.Counter(), collections.Counter()
    for w, n in words.items():
        if w in family:
            fam_steps[family[w]] += n
            fam_words[family[w]] += 1
    classified = sum(fam_steps.values())
    unclassified = {w: n for w, n in words.items() if w not in family}

    def ranked(c):
        return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))

    def by_family(c):
        out = collections.Counter()
        for w, n in c.items():
            out[family.get(w, "unclassified")] += n
        return dict(sorted(out.items()))

    result = {
        "about": {
            "what": "tactic steps counted from Lean source text by a lexical rule; nothing was elaborated or built",
            "commit": commit,
            "rule": ct.RULE,
            "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
            "families_sha256": hashlib.sha256(fam_path.read_bytes()).hexdigest(),
            "files_sha256": digest.hexdigest(),
            "files": "every .lean file git tracks, Challenge.lean included",
            "sources": dict(sorted(sources.items())),
        },
        "totals": {"files": len(paths), "declarations": sum(k["declarations"] for k in kinds.values()),
                   "with_by": sum(k["with_by"] for k in kinds.values()), "with_by_and_no_step": no_steps,
                   "steps": sum(words.values()), "classified": classified,
                   "unclassified": sum(unclassified.values()), "unclassified_words": len(unclassified),
                   "sorry_tokens": n_sorry},
        "kinds": {k: kinds[k] for k in sorted(kinds)},
        "families": {name: {"say": data["families"][name]["say"], "steps": fam_steps[name], "words": fam_words[name],
                            "listed": len(data["families"][name]["tactics"])}
                     for name in sorted(data["families"], key=lambda f: (-fam_steps[f], f))},
        "words": [{"word": w, "family": family[w], "steps": n, "declarations": using[w], "origin": origin(w)}
                  for w, n in ranked({w: n for w, n in words.items() if w in family})],
        "never_seen": sorted(w for w in family if w not in words),
        "project_declared": {"words": len(gln_declared), "declarations": sum(gln_declared.values()),
                             "also_library": sorted(w for w in gln_declared if w in lib_origin),
                             "never_counted": sorted(w for w in gln_declared if w not in words and w not in lib_origin)},
        "unclassified": [{"word": w, "steps": n} for w, n in ranked(unclassified)[:TOP_UNCLASSIFIED]],
        "areas": {a: {"files": v["files"], "declarations": v["declarations"], "with_by": v["with_by"],
                      "steps": v["steps"], "families": by_family(v["words"]),
                      "top": [[w, n] for w, n in ranked(v["words"])[:6]]}
                  for a, v in sorted(areas.items())},
        "histogram": hist,
        "heaviest": [{"file": f, "line": line, "name": name, "kind": kind, "steps": -n, "families": by_family(c),
                      "top": [[w, k] for w, k in ranked(c)[:5]]} for n, f, line, name, kind, c in heavy],
        "findings": sorted(findings, key=lambda x: (x["family"], x["file"], x["declared_line"], x["word"])),
        "sorry_files": dict(sorted(sorry_files.items())),
        "results": dict(sorted(results.items())),
        "attributes": [[w, n] for w, n in ranked(attributes)[:TOP_ATTRIBUTES]],
    }
    text = json.dumps(result, ensure_ascii=False, indent=1, sort_keys=False) + "\n"
    pathlib.Path(opts["--out"]).write_text(text, encoding="utf-8")
    t = result["totals"]
    print(f"tactics: {t['files']} files, {t['declarations']} declarations, {t['with_by']} with a `by`, {t['steps']} "
          f"steps: {t['classified']} in a family, {t['unclassified']} unclassified under {t['unclassified_words']} "
          f"words; {t['sorry_tokens']} `sorry` tokens in {len(sorry_files)} files; {len(findings)} findings")
    print(f"tactics: wrote {opts['--out']}: set TACTICS_SHA256 in diagrams/src/gln.py to\n  "
          f"{hashlib.sha256(text.encode()).hexdigest()}\nand re-read T54")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
