"""The sources of the gln diagrams, read and checked: the pins, the readers, and what every poster shares.

Three sources, each pinned:

  the checkout    constantterm/gln at GLN_COMMIT, a sibling directory (../gln, or $GLN_CHECKOUT). Read at build
                  time: Challenge.lean, comparator.json, Results/{Main,Definitions,Beyond}.lean, lean-toolchain,
                  lakefile.toml. The build fails if the checkout is at another commit or if one of these files
                  differs from the commit's.
  the tree        src/gln-tree.json, written by tools/scan-tree.py from every Lean file of the checkout: sizes and
                  imports. Pinned by TREE_SHA256 and by the commit it records.
  the page        src/sutherland.json, written by tools/read-page.py from Andrew Sutherland's verification page.
                  Pinned by PAGE_SHA256. The page is updated as its checks end, so a new reading stops the build
                  until the posters that paraphrase it (F1, R1's band 3) have been re-read.

No Lean is built or elaborated. What is read from the Lean files is read as text, by the rules written at each
reader below; a poster that shows such a reading says so. Standard library only.
"""
import collections
import hashlib
import json
import os
import pathlib
import re
import subprocess
import types

import lib

HERE = pathlib.Path(__file__).resolve().parent
REPO = "constantterm/gln"

# --- the pins. Moving one is deliberate: bump, regenerate, fix what the checks report (proof-posters:moving-pins).
GLN_COMMIT = "9924a353b78b2920c20fdf585ae0e302d6206451"       # the checkout every poster reads
CHECKED_COMMIT = "2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474"   # the commit the page says was built and checked
CHANGED_SINCE_CHECKED = ["README.md"]                         # git diff --name-only CHECKED_COMMIT GLN_COMMIT
TREE_SHA256 = "0af39b04b60db23ccd843a39053fbd83f9539c67dcc3e7cf142ccef9bdece98d"
PAGE_SHA256 = "78ccde5ac8001168a9778f196e4b15f2c4f50729eca4d6d2a4999993009e5797"
USES_SHA256 = "a9e729232cf32812c530b0562cad5710f31e532e19a8710c0768c77cf018eea2"       # src/lean-uses.json, written by tools/lean-deps from the solution export
TRACE_SHA256 = "504a07c7d2a3d31673dbd7882623a5925fd500eec921eb14e61cba63258ecb83"      # src/lean-traces.json, written by tools/lean-deps/trace.py
GATES_SHA256 = "d405dab779b8723a8c354f513798dc7209022cbb9f78e543df6e70e9e5652532"      # src/lean-gates.json, written by tools/lean-deps/gates.py
LIBRARY_SHA256 = "6106469c7d843661202ca01817f2140a2a8b7c73486659800918e816b68c83b5"    # src/lean-library.json, written by tools/lean-deps/library.py
# The library's sources lean-library.json was read from: the revisions the checkout's lake-manifest.json gives for
# mathlib and batteries, and the commit of the Lean tag lean-toolchain names. load_library compares all three.
MATHLIB_COMMIT = "d13f23b723b8a846827a245b89c10fc7d3f11612"
BATTERIES_COMMIT = "f2effa3d803fda822b1f97b806c47cf2adfbcbc2"
LEAN_COMMIT = "5045d0056413266e57c625dcd7c365b10e377c52"
READINGS_SHA256 = "a20141e185a6f0919b25d328b920820afa59d34c9ac5aae9fd0d5fd7441a02a4"   # src/readings-checked.json, written by tools/check-readings.py from a second reading of T45 to T51
TACTICS_SHA256 = "7019cfaaf888e8f712ab75e186f7aa9080736fcc40423c83709f90851691960f"    # src/lean-tactics.json, written by tools/lean-tactics/tactics.py
DEPTH_SHA256 = "fe4fa09d0d55f8f7a955d5a26abf8bbbaeb0f8ba710bfef55818f9c07e1e7294"      # src/lean-depth.json, written by tools/lean-deps/depth.py
CROSSCHECK_SHA256 = "6bdc75eaf167e237dfbe3860e149fcde530f27c0b1f676ad4dc6df318f91cff8" # src/lean-crosscheck.json, written by tools/lean-deps/crosscheck.py from the graph gln-proof-forensics publishes
REACH_SHA256 = "4cf5c38118b5c396dae85e04661c824680ed610a339ce00074644f76fd894c08"      # src/lean-reach.json, written by tools/lean-deps/reach.py
RECORD_SHA256 = "7149425ac35f52b817f8bc8c3703ab0c46abc4379716653a03b6b1a92c4e3010"     # src/page-record.json, written by tools/read-record.py from the files the page links

ROOT = pathlib.Path(os.environ.get("GLN_CHECKOUT") or HERE.parents[2] / "gln").resolve()
BLOB = f"https://github.com/{REPO}/blob/{GLN_COMMIT}/"
TREE = f"https://github.com/{REPO}/tree/{GLN_COMMIT}/"
CHALLENGE, COMPARATOR = "Challenge.lean", "comparator.json"
RESULT_FILES = ["Results/Main.lean", "Results/Definitions.lean", "Results/Beyond.lean"]
READ = [CHALLENGE, COMPARATOR, *RESULT_FILES, "Results/All.lean", "lean-toolchain", "lakefile.toml"]
NS = "Results"                                                # the namespace of the theorems the posters draw

# --- the caveats, written once (recording-expectations, section 5)
NOT_BUILT = ("**No Lean was built or elaborated for these posters.** A card says what a statement is, as text, "
             "not that it is proved; what was checked by machine, and by whom, is on F1.")
LEXICAL = "read as text by a recorded rule (`diagrams/README.md`), not by Lean"


def _git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True)
    if r.returncode:
        raise ValueError(f"git {' '.join(args)} failed in {ROOT}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8")


def short(commit, n=12):
    return commit[:n]


def num(n):
    """An integer with thin grouping: 18,164,368."""
    return f"{n:,}"


def url(path, line=None, end=None):
    """A file of the checkout at GLN_COMMIT, optionally at a line or a range of lines."""
    frag = "" if line is None else f"#L{line}" + (f"-L{end}" if end and end != line else "")
    return BLOB + path + frag


def at(path, line=None, end=None, text=None):
    """A code run naming a file and line, linked to it at the pin."""
    label = text or (path if line is None else f"{path}:{line}")
    return f"[[@{url(path, line, end)}|`{label}`]]"


# ---------------------------------------------------------------------------------------------------------------
# Reading a Lean statement as text.
#
# The rule for a theorem: a line that starts `theorem NAME : ` inside `namespace Results`, with the indented lines
# that follow it. The statement runs to the first `:=` outside brackets; the proof is the rest.
#
# The rule for clauses: a statement's clauses are the leaves reached by splitting at ` ∧ ` outside brackets, going
# into a parenthesised conjunct, into the body of a leading ∀ or ∃ binder (after its first comma outside
# brackets), and into the conclusion of ` → `. A binder met after a connective takes the rest of the statement, as
# in Lean. `open … in` before a statement is skipped. This counts the conjuncts a reader sees; it is not Lean's
# parser, and the count it gives is compared with the page's for every theorem the page counts.

_OPEN, _CLOSE = "([{⟨", ")]}⟩"
_IDENT = r"[A-Za-z_][\w'!?]*(?:\.[A-Za-z_][\w'!?]*)*"


def split_top(s, sep):
    """s split at each sep outside brackets."""
    parts, depth, cur, i = [], 0, [], 0
    while i < len(s):
        c = s[i]
        if c in _OPEN:
            depth += 1
        elif c in _CLOSE:
            depth -= 1
        if depth == 0 and s.startswith(sep, i):
            parts.append("".join(cur))
            cur = []
            i += len(sep)
            continue
        cur.append(c)
        i += 1
    parts.append("".join(cur))
    return parts


def unwrap(s):
    """s without the parentheses that enclose all of it."""
    s = s.strip()
    while s.startswith("("):
        depth = 0
        for i, c in enumerate(s):
            if c in _OPEN:
                depth += 1
            elif c in _CLOSE:
                depth -= 1
                if depth == 0:
                    break
        if i != len(s) - 1:
            break
        s = s[1:-1].strip()
    return s


def _binder_after_connective(s):
    depth = 0
    for i, c in enumerate(s):
        if c in _OPEN:
            depth += 1
        elif c in _CLOSE:
            depth -= 1
        elif depth == 0 and i and c in "∀∃":
            return i
    return -1


def clauses(statement):
    s = unwrap(statement)
    m = re.match(r"open [^()]*? in ", s)
    if m:
        s = unwrap(s[m.end():])
    if s[0] in "∀∃" and not s.startswith("∃!"):
        body = split_top(s, ",")
        if len(body) < 2:
            raise ValueError(f"a binder with no comma: {s[:80]!r}")
        return clauses(",".join(body[1:]))
    i = _binder_after_connective(s)
    head, tail = (s, None) if i < 0 else (s[:i] + "§", s[i:])
    out = []
    for c in split_top(split_top(head, " → ")[-1], " ∧ "):
        c = c.strip()
        if c == "§":
            out += clauses(tail)
        elif "§" in c:
            raise ValueError(f"a binder inside a conjunct the rule does not split: {c[:80]!r}")
        elif unwrap(c) != c:
            out += clauses(c)
        else:
            out.append(c)
    return out


def head_of(clause):
    """The first name of a clause, past a negation, a `type_of%` and a binder: what the clause is an instance of."""
    s = clause
    for _ in range(4):
        s = s.strip()
        s = re.sub(r"^(¬|type_of%|@)\s*", "", s)
        s = unwrap(s)
        if s[:1] in "∀∃":
            s = ",".join(split_top(s, ",")[1:])
    m = re.match(_IDENT, s.strip())
    return m.group(0) if m else None


def read_theorems(text):
    """name -> (line, statement, proof) for the theorems of namespace Results in a file's text, in order."""
    lines, out, inside, i = text.split("\n"), {}, False, 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith(f"namespace {NS}"):
            inside = True
        elif ln.startswith(f"end {NS}"):
            inside = False
        m = re.match(r"theorem (\S+) : ", ln)
        if inside and m:
            j = i + 1
            while j < len(lines) and lines[j].startswith(" "):
                j += 1
            body = "\n".join(lines[i:j])[m.end():]
            parts = split_top(body, ":=")
            if len(parts) < 2 or m.group(1) in out:
                raise ValueError(f"theorem {m.group(1)} at line {i + 1}: no `:=`, or stated twice")
            out[m.group(1)] = (i + 1, j, parts[0].strip(), ":=".join(parts[1:]).strip())
            i = j
            continue
        i += 1
    return out


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------------------------------------------
# Reading the challenge file as text.
#
# The rule for declarations: a line at column 0 that starts, after attributes and modifiers, with one of the
# keywords of KEYWORDS, is a declaration of that kind; its name is the next word, prefixed by the namespaces open
# at that line (`namespace X` pushes, `section` pushes an unnamed scope, `end` pops, `new_file` clears). Instances
# are counted and not named. A declaration inside a `mutual` block or generated by a macro is not seen.

KEYWORDS = ["def", "abbrev", "theorem", "lemma", "structure", "class", "inductive", "instance", "opaque", "axiom"]
_DECL = re.compile(r"(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|unsafe|partial|nonrec|scoped|local)\s+)*"
                   r"(" + "|".join(KEYWORDS) + r")\b\s*(?:\(priority[^)]*\)\s*)?(\S+)?")


def read_challenge(text):
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    scopes, decls, kinds, instances = [], {}, collections.Counter(), {}
    new_files, by_root = [], collections.Counter()
    for i, ln in enumerate(lines, 1):
        m = re.match(r"namespace (\S+)", ln)
        if m:
            scopes.append(m.group(1))
            continue
        if re.match(r"(noncomputable )?section\b", ln):
            scopes.append(None)
            continue
        if re.match(r"end\b", ln):
            if scopes:
                scopes.pop()
            continue
        if re.match(r"new_file\b", ln):
            new_files.append(i)
            scopes = []
        m = _DECL.match(ln)
        if m:
            kinds[m.group(1)] += 1
            space = ".".join(s for s in scopes if s)
            if m.group(2) and m.group(1) != "instance":
                name = m.group(2).rstrip(":")
                full = name[7:] if name.startswith("_root_.") else (f"{space}.{name}" if space else name)
                decls.setdefault(full, (i, m.group(1)))
            elif m.group(2) and re.fullmatch(_IDENT, m.group(2)):       # an instance with a name of its own
                instances.setdefault(f"{space}.{m.group(2)}" if space else m.group(2), (i, "instance"))
            by_root[space.split(".")[0] if space else ""] += 1
    return types.SimpleNamespace(
        n_lines=len(lines), lines=lines, decls=decls, instances=instances, kinds=dict(kinds), new_files=new_files, by_root=dict(by_root),
        sorries=sum(len(re.findall(r"\bsorry\b", ln)) for ln in lines),
        imports=[ln.split()[1] for ln in lines if ln.startswith("import ")])


# ---------------------------------------------------------------------------------------------------------------

_LOADED = None


def load():
    """Everything the posters read, checked against the pins. Cached: one load per run."""
    global _LOADED
    if _LOADED is not None:
        return _LOADED
    if not (ROOT / ".git").exists():
        raise ValueError(f"no gln checkout at {ROOT}: clone {REPO} beside this repository, or set GLN_CHECKOUT")
    head = _git("rev-parse", "HEAD").strip()
    if head != GLN_COMMIT:
        raise ValueError(f"the gln checkout is at {short(head)}, the posters are drawn from GLN_COMMIT "
                         f"{short(GLN_COMMIT)}: check that commit out, or move the pin (proof-posters:moving-pins)")
    dirty = _git("status", "--porcelain", "--", *READ).strip()
    if dirty:
        raise ValueError(f"files the posters read differ from GLN_COMMIT in the checkout: {dirty!r}")
    changed = sorted(f for f in _git("diff", "--name-only", CHECKED_COMMIT, GLN_COMMIT).split("\n") if f)
    if changed != CHANGED_SINCE_CHECKED:
        raise ValueError(f"between CHECKED_COMMIT {short(CHECKED_COMMIT)} and GLN_COMMIT {short(GLN_COMMIT)} the files "
                         f"{changed} changed, CHANGED_SINCE_CHECKED says {CHANGED_SINCE_CHECKED}: the page's checks "
                         "are of another tree than the posters'; re-read F1")

    def read(path):
        return (ROOT / path).read_text(encoding="utf-8")

    def sha(path):
        return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()

    g = types.SimpleNamespace(commit=GLN_COMMIT, checked=CHECKED_COMMIT, changed=changed)

    # the two derived files
    raw = (HERE / "gln-tree.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != TREE_SHA256:
        raise ValueError("src/gln-tree.json does not hash to TREE_SHA256: read what tools/scan-tree.py changed, "
                         "re-read F3, and update the pin")
    g.tree = json.loads(raw)
    if g.tree["commit"] != GLN_COMMIT:
        raise ValueError(f"src/gln-tree.json was read at {short(g.tree['commit'])}, the posters are drawn from "
                         f"{short(GLN_COMMIT)}: run tools/scan-tree.py --update")
    raw = (HERE / "sutherland.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != PAGE_SHA256:
        raise ValueError("src/sutherland.json does not hash to PAGE_SHA256: tools/read-page.py recorded a new reading "
                         "of the page; re-read F1 and R1's band 3 against it, and update the pin")
    g.page = json.loads(raw)
    if g.page["library"]["commit"] != CHECKED_COMMIT:
        raise ValueError(f"the page checks {short(g.page['library']['commit'])}, CHECKED_COMMIT is "
                         f"{short(CHECKED_COMMIT)}: move the pin and re-read F1")

    # the challenge
    g.sha256 = {CHALLENGE: sha(CHALLENGE), COMPARATOR: sha(COMPARATOR)}
    g.comparator = json.loads(read(COMPARATOR))
    g.names = g.comparator["theorem_names"]
    if len(set(g.names)) != len(g.names):
        raise ValueError("comparator.json names a theorem twice")
    g.challenge = read_challenge(read(CHALLENGE))
    g.toolchain = read("lean-toolchain").strip()
    lake = read("lakefile.toml")
    g.mathlib_rev = re.search(r'name = "mathlib"\ngit = "[^"]*"\nrev = "(\w+)"', lake).group(1)
    g.lean_libs = len(re.findall(r"^\[\[lean_lib\]\]", lake, flags=re.M))

    # the theorems: stated in the challenge, proved in Results/*.lean
    stated = read_theorems("\n".join(g.challenge.lines))
    proved = {}
    for f in RESULT_FILES:
        for k, v in read_theorems(read(f)).items():
            if k in proved:
                raise ValueError(f"{NS}.{k} is proved in {proved[k][0]} and in {f}")
            proved[k] = (f, *v)
    listed = [n[len(NS) + 1:] for n in g.names if n.startswith(NS + ".")]
    if not (listed == list(stated) and set(listed) == set(proved)):
        raise ValueError(f"the theorems of {NS} differ between comparator.json ({len(listed)}), Challenge.lean "
                         f"({len(stated)}) and Results/*.lean ({len(proved)}), or their order does")
    g.theorems, g.by_name = [], {}
    for k in listed:
        c_line, c_end, c_stmt, c_proof = stated[k]
        f, line, end, stmt, proof = proved[k]
        t = types.SimpleNamespace(
            name=k, file=f, line=line, end=end - 1, ch_line=c_line, ch_end=c_end - 1,
            statement=norm(stmt), identical=(c_stmt == stmt), ch_proof=norm(c_proof), proof=proof,
            parts=[p for p in re.findall(r"type_of% @(\w+)", stmt)],
            cites=sorted(o for o in listed if o != k and re.search(rf"(?<![\w.]){re.escape(o)}(?![\w'])", proof)))
        t.composite = bool(t.parts) and norm(stmt).replace("(", "").replace(")", "") == \
            " ∧ ".join(f"type_of% @{p}" for p in t.parts)
        t.clauses = clauses(t.statement)
        t.heads = [head_of(c) for c in t.clauses]
        g.theorems.append(t)
        g.by_name[k] = t
    for t in g.theorems:
        bad = [p for p in t.parts if p not in g.by_name]
        if bad:
            raise ValueError(f"{t.name} takes the type of {bad}, which are not theorems of {NS}")

    lib.PINNED[:] = [BLOB, TREE] + [f"https://github.com/{r}/blob/{c}/" for r, c in (
        ("leanprover-community/mathlib4", MATHLIB_COMMIT), ("leanprover-community/batteries", BATTERIES_COMMIT),
        ("leanprover/lean4", LEAN_COMMIT))]
    lib.SOURCES.clear()
    lib.SOURCES.update({"page": g.page["url"], "procedure": g.page["procedure_url"]})
    _LOADED = g
    return g


def load_uses(g):
    """src/lean-uses.json, checked: its hash, the export it was read from against the page's, and its commits."""
    raw = (HERE / "lean-uses.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != USES_SHA256:
        raise ValueError("src/lean-uses.json does not hash to USES_SHA256: read what tools/lean-deps changed, "
                         "re-read T1, and update the pin")
    u = json.loads(raw)
    ex = g.page["export"]
    if (u["export"]["sha256"] != ex["sha256"] or u["export"]["counts"]["records"] != ex["declarations"]
            or u["export"]["counts"]["lines"] != ex["lines"]):
        raise ValueError("src/lean-uses.json was read from another export than the one the page describes: "
                         "rebuild it (tools/lean-deps/README.md)")
    if u["export"]["library_commit"] != CHECKED_COMMIT or u["declared_at"] != GLN_COMMIT:
        raise ValueError(f"src/lean-uses.json is of the library at {short(u['export']['library_commit'])} with the "
                         f"sources' names read at {short(u['declared_at'])}; the pins are {short(CHECKED_COMMIT)} "
                         f"and {short(GLN_COMMIT)}: rebuild it")
    if [t["name"] for t in u["theorems"]] != [t.name for t in g.theorems]:
        raise ValueError("src/lean-uses.json lists other theorems than comparator.json")
    return u


def load_crosscheck(g, u):
    """src/lean-crosscheck.json, checked: its hash; that it was made from the export and the index lean-uses.json
    was (the export's record, the count of declarations and of references); that the other graph names the commit
    of gln and the export the pins name; its theorems against the checkout's, and what lies under each, by our
    rule, against lean-uses.json. Allows the one link out to the release the other graph is an asset of."""
    raw = (HERE / "lean-crosscheck.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != CROSSCHECK_SHA256:
        raise ValueError("src/lean-crosscheck.json does not hash to CROSSCHECK_SHA256: read what "
                         "tools/lean-deps/crosscheck.py changed, re-read T1's band 5, and update the pin")
    a = json.loads(raw)
    d = u["declarations"]
    if a["export"] != u["export"] or (a["names"]["ours"], a["references"]["ours"]) != (d["all"], d["references"]):
        raise ValueError("src/lean-crosscheck.json was made from another export or another index of it than "
                         "src/lean-uses.json: rebuild it (tools/lean-deps/README.md)")
    t = a["theirs"]
    if (t["gln_commit"] != GLN_COMMIT or t["export_sha256_compressed"] != g.page["export"]["sha256"]["compressed"]
            or t["export_lines"] != g.page["export"]["lines"]):
        raise ValueError("src/lean-crosscheck.json: the other graph is of another commit of gln or another export "
                         "than the pins name")
    under = {x["name"]: x["closure"]["all"] for x in u["theorems"]}
    if {x["name"]: x["declarations"] for x in a["theorems"]} != under or \
            [x["name"] for x in a["theorems"]] != [x.name for x in g.theorems]:
        raise ValueError("src/lean-crosscheck.json and src/lean-uses.json list other theorems, or count what lies "
                         "under one differently: rebuild it")
    lib.SOURCES["the other reading's release"] = t["url"]
    return a


def load_reach(g, u):
    """src/lean-reach.json, checked: its hash; its export and commit against lean-uses.json; its roots against the
    checkout's theorems followed by its own targets; what lies under each theorem against lean-uses.json; and
    that every root answers for every target but itself."""
    raw = (HERE / "lean-reach.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != REACH_SHA256:
        raise ValueError("src/lean-reach.json does not hash to REACH_SHA256: read what tools/lean-deps/reach.py "
                         "changed, re-read T56, and update the pin")
    a = json.loads(raw)
    if a["export"] != u["export"] or a["declared_at"] != GLN_COMMIT:
        raise ValueError("src/lean-reach.json was read from another export or commit than src/lean-uses.json: "
                         "rebuild it (tools/lean-deps/README.md)")
    targets = [t["name"] for t in a["targets"]]
    roots = [(r["name"], r["theorem"]) for r in a["from"]]
    if roots != [(t.name, True) for t in g.theorems] + [(t, False) for t in targets]:
        raise ValueError("src/lean-reach.json asks from other roots than the theorems of comparator.json and its "
                         "own targets")
    under = {x["name"]: x["closure"]["all"] for x in u["theorems"]}
    off = {r["name"]: (r["under"], under[r["name"]]) for r in a["from"] if r["theorem"] and r["under"] != under[r["name"]]}
    if off:
        raise ValueError(f"src/lean-reach.json and src/lean-uses.json count what lies under a theorem "
                         f"differently: {off}")
    for r in a["from"]:
        if sorted(r["to"]) != sorted(t for t in targets if t != r["name"]):
            raise ValueError(f"src/lean-reach.json: {r['name']} does not answer for every target but itself")
    return a


def load_gates(g, traces):
    """src/lean-gates.json, checked: its hash, its export and commits, and that its gates are the chains of
    lean-traces.json, each once, in the order the theorems first reach them."""
    raw = (HERE / "lean-gates.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != GATES_SHA256:
        raise ValueError("src/lean-gates.json does not hash to GATES_SHA256: read what tools/lean-deps changed, "
                         "re-read T33 to T44, and update the pin")
    a = json.loads(raw)
    if a["export"] != traces["export"] or a["declared_at"] != GLN_COMMIT:
        raise ValueError("src/lean-gates.json was read from another export or at another commit than "
                         "src/lean-traces.json: rebuild it (tools/lean-deps/README.md)")
    order = []
    for tr in traces["traces"].values():
        for c in tr["gates"]["chain"]:
            if c["name"] not in order:
                order.append(c["name"])
    if a["order"] != order or set(a["gates"]) != set(order):
        raise ValueError("src/lean-gates.json lists other gates than the chains of src/lean-traces.json: rebuild it")
    return a


def load_library(g, gates):
    """src/lean-library.json, checked: its hash; its export and commit against lean-gates.json; the revision of
    every package against the checkout's lake-manifest.json, both ways; the toolchain against lean-toolchain; the
    three commits the posters link to against the pins; and each first gate's counts against lean-gates.json."""
    raw = (HERE / "lean-library.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != LIBRARY_SHA256:
        raise ValueError("src/lean-library.json does not hash to LIBRARY_SHA256: read what tools/lean-deps/library.py "
                         "changed, re-read T53, and update the pin")
    a = json.loads(raw)
    if a["export"] != gates["export"] or a["declared_at"] != GLN_COMMIT or a["first_gates"] != gates["first_gates"]:
        raise ValueError("src/lean-library.json was read from another export, commit or set of gates than "
                         "src/lean-gates.json: rebuild it (tools/lean-deps/README.md)")
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    pinned = {p["name"]: p["rev"] for p in manifest["packages"]}
    read = {k: v["rev"] for k, v in a["sources"].items() if k != "lean4"}
    if read != pinned or a["toolchain"] != g.toolchain or pinned["mathlib"] != g.mathlib_rev:
        raise ValueError(f"src/lean-library.json read the library at {read} for {a['toolchain']}; the checkout's "
                         f"lake-manifest.json pins {pinned} and lean-toolchain says {g.toolchain}: fetch those "
                         "revisions and rebuild it")
    links = (a["sources"]["mathlib"]["rev"], a["sources"]["batteries"]["rev"], a["sources"]["lean4"]["rev"])
    if links != (MATHLIB_COMMIT, BATTERIES_COMMIT, LEAN_COMMIT):
        raise ValueError(f"src/lean-library.json read mathlib, batteries and Lean at {links}; MATHLIB_COMMIT, "
                         f"BATTERIES_COMMIT and LEAN_COMMIT say {(MATHLIB_COMMIT, BATTERIES_COMMIT, LEAN_COMMIT)}")
    for name in a["first_gates"]:
        L, mine = gates["gates"][name]["library"], a["gates"][name]
        if (mine["all"], len(mine["direct"])) != (L["all"], L["direct"]) or sum(mine["how"].values()) != L["all"]:
            raise ValueError(f"src/lean-library.json counts {mine['all']} declarations of the library under {name}, "
                             f"{len(mine['direct'])} direct; src/lean-gates.json {L['all']} and {L['direct']}")
    return a


def load_depth(g, traces):
    """src/lean-depth.json, checked: its hash; its export and commit against lean-traces.json; its theorems against
    the checkout's; what lies under each theorem against that theorem's trace; the names it marks against the
    routes and chains of the traces, both ways; and its sectors against the tree's directories."""
    raw = (HERE / "lean-depth.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != DEPTH_SHA256:
        raise ValueError("src/lean-depth.json does not hash to DEPTH_SHA256: read what tools/lean-deps/depth.py "
                         "changed, re-read T55, and update the pin")
    a = json.loads(raw)
    if a["export"] != traces["export"] or a["declared_at"] != GLN_COMMIT:
        raise ValueError("src/lean-depth.json was read from another export or commit than src/lean-traces.json: "
                         "rebuild it (tools/lean-deps/README.md)")
    if a["theorems"] != [t.name for t in g.theorems] or sorted(a["nearest"]) != sorted(a["theorems"]):
        raise ValueError("src/lean-depth.json lists other theorems than comparator.json")
    off = {k: (v["under"], traces["traces"][k]["under"]["all"]) for k, v in a["nearest"].items()
           if v["under"] != traces["traces"][k]["under"]["all"]}
    if off:
        raise ValueError(f"src/lean-depth.json and src/lean-traces.json count what lies under a theorem "
                         f"differently: {off}")
    drawn = {e["name"] for t in traces["traces"].values() for e in t["route"] + t["gates"]["chain"]}
    if set(a["marks"]) != drawn:
        raise ValueError("src/lean-depth.json marks other names than the routes and chains of src/lean-traces.json")
    extra = set(a["sectors"]) - set(g.tree["areas"]) - {"library", "several", "unplaced"}
    if extra or sum(a["sectors"].values()) != a["under"]["all"] or len(a["cells"]) != a["depth"] + 1:
        raise ValueError(f"src/lean-depth.json: sectors {sorted(extra)} are no directory of the tree, or its "
                         "sectors and rings do not add up")
    return a


def load_record(g):
    """src/page-record.json, checked: its hash, and that it was read from the page src/sutherland.json records.
    Every file it read becomes a source a poster may link to (lib.SOURCES)."""
    raw = (HERE / "page-record.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != RECORD_SHA256:
        raise ValueError("src/page-record.json does not hash to RECORD_SHA256: read what tools/read-record.py "
                         "changed, re-read F4 against the record, and update the pin")
    r = json.loads(raw)
    if r["about"]["page_sha256"] != g.page["page_sha256"] or r["about"]["url"] != g.page["url"]:
        raise ValueError("src/page-record.json was read from another state of the page than src/sutherland.json: "
                         "fetch the record again (tools/read-record.py --fetch) and re-read F4")
    paths = [f["path"] for f in r["files"]]
    if len(set(paths)) != len(paths) or r["about"]["files"] != len(paths):
        raise ValueError("src/page-record.json lists a file twice, or miscounts its files")
    lib.SOURCES.update({"record:" + p: g.page["url"] + p for p in paths + r["about"]["not_fetched"]})
    return r


def record_link(g, path, text=None):
    """A code run naming a file of the page's record, linked to it on the page's server. The link is to a file
    that can change; page-record.json holds the hash of the copy that was read."""
    return f"[[@{g.page['url']}{path}|`{text or path.rsplit('/', 1)[-1]}`]]"


def load_tactics(g):
    """src/lean-tactics.json, checked: its hash; the commit whose text was counted; that it counted every Lean file
    of the tree and the challenge file, directory by directory; the revision of every package whose syntax
    declarations it read against the checkout's lake-manifest.json, both ways, and Lean's against LEAN_COMMIT; and
    that it names the theorems of Results."""
    raw = (HERE / "lean-tactics.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != TACTICS_SHA256:
        raise ValueError("src/lean-tactics.json does not hash to TACTICS_SHA256: read what "
                         "tools/lean-tactics/tactics.py changed, re-read T54, and update the pin")
    a = json.loads(raw)
    if a["about"]["commit"] != GLN_COMMIT:
        raise ValueError(f"src/lean-tactics.json counted the text at {short(a['about']['commit'])}; the pin is "
                         f"{short(GLN_COMMIT)}: rebuild it (tools/lean-tactics/README.md)")
    files = {k: v["files"] for k, v in a["areas"].items()}
    want = {k: v["files"] for k, v in g.tree["areas"].items()} | {CHALLENGE: 1}
    if files != want:
        raise ValueError(f"src/lean-tactics.json counted the files {files}; gln-tree.json and the challenge file "
                         f"give {want}")
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
    pinned = {p["name"]: p["rev"] for p in manifest["packages"]}
    read = {k: v for k, v in a["about"]["sources"].items() if k != "lean4"}
    if read != pinned or a["about"]["sources"]["lean4"] != LEAN_COMMIT:
        raise ValueError(f"src/lean-tactics.json read the library's syntax at {a['about']['sources']}; the "
                         f"checkout's lake-manifest.json pins {pinned} and LEAN_COMMIT is {LEAN_COMMIT}")
    if sorted(a["results"]) != sorted(t.name for t in g.theorems):
        raise ValueError(f"src/lean-tactics.json found the theorems {sorted(a['results'])} in {NS}; the checkout "
                         f"has {sorted(t.name for t in g.theorems)}")
    return a


TACTIC_REPOS = {"lean4": ("leanprover/lean4", LEAN_COMMIT), "mathlib": ("leanprover-community/mathlib4", MATHLIB_COMMIT),
                "batteries": ("leanprover-community/batteries", BATTERIES_COMMIT)}


def origin_link(o, text=None):
    """A code run for where a tactic word is declared (lean-tactics.json's `origin`), linked at the pinned
    revision when the package is one the posters link to."""
    label = text or f"{o['file'].rsplit('/', 1)[-1]}:{o['line']}"
    if o["where"] == "project":
        return at(o["file"], o["line"], text=label)
    if o["where"] in TACTIC_REPOS:
        repo, rev = TACTIC_REPOS[o["where"]]
        return f"[[@https://github.com/{repo}/blob/{rev}/{o['file']}#L{o['line']}|`{label}`]]"
    return f"`{label}`"


def library_url(a, package, path, line=None):
    """A file of one of the library's packages at the revision lean-library.json read it at."""
    s = a["sources"][package]
    return f"{s['url']}/blob/{s['rev']}/{path}" + (f"#L{line}" if line else "")


def load_readings(g):
    """src/readings-checked.json, checked: its hash, the commit whose text was read, and that it says who read.
    What it holds is a second reader's verdict on each hand-written reading of T45 to T51, under the hash of the
    reading: the posters compare those hashes with their readings both ways."""
    raw = (HERE / "readings-checked.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != READINGS_SHA256:
        raise ValueError("src/readings-checked.json does not hash to READINGS_SHA256: read what "
                         "tools/check-readings.py changed, re-read T52, and update the pin")
    r = json.loads(raw)
    if r["commit"] != g.commit or not r["by"].strip():
        raise ValueError(f"src/readings-checked.json is a second reading at {short(r['commit'])} by {r['by']!r}; "
                         f"the posters are drawn from {short(g.commit)}: have the readings read again")
    return r


def load_traces(g):
    """src/lean-traces.json, checked as load_uses checks lean-uses.json: its hash, its export, its commits."""
    raw = (HERE / "lean-traces.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != TRACE_SHA256:
        raise ValueError("src/lean-traces.json does not hash to TRACE_SHA256: read what tools/lean-deps changed, "
                         "re-read the trace posters, and update the pin")
    t = json.loads(raw)
    ex = g.page["export"]
    if (t["export"]["sha256"] != ex["sha256"] or t["export"]["counts"]["records"] != ex["declarations"]
            or t["export"]["counts"]["lines"] != ex["lines"]):
        raise ValueError("src/lean-traces.json was read from another export than the one the page describes: "
                         "rebuild it (tools/lean-deps/README.md)")
    if t["export"]["library_commit"] != CHECKED_COMMIT or t["declared_at"] != GLN_COMMIT:
        raise ValueError("src/lean-traces.json was read at other commits than the pins: rebuild it")
    return t


# ---------------------------------------------------------------------------------------------------------------
# Reading one declaration of a library file as text.
#
# The rule: the file is read at GLN_COMMIT from git, not from the working tree. The declaration is found by
# read_challenge's rule (a keyword at column 0, its name prefixed by the namespaces open there). It runs from
# that line through the indented lines that follow. An `instance` with a name of its own is found the same way
# (read_challenge keeps those apart: it does not count them among the names a file declares). Its statement is the text before the first `:=` outside
# brackets that does not belong to a `let` (a `:=` with a `let` since the previous one, or since the start, is the
# let's own); the rest is its proof. Variables the statement uses (`variable` lines above it) and the notation in
# force are not part of the text, so a statement quoted this way is the author's line, not a closed proposition.

_SOURCES = {}


def source(path):
    """The text of a file of the checkout at GLN_COMMIT."""
    if path not in _SOURCES:
        _SOURCES[path] = _git("show", f"{GLN_COMMIT}:{path}")
    return _SOURCES[path]


def read_block(path, name):
    """The declaration `name` of the file `path` as lines: where it starts and ends, its keyword, its text."""
    text = source(path)
    r = read_challenge(text)
    found = r.decls.get(name) or r.instances.get(name)
    if not found:
        raise ValueError(f"{path} does not declare {name} by the rule for declarations")
    lines = text.split("\n")
    i = found[0] - 1
    j = i + 1
    while j < len(lines) and lines[j].startswith(" "):
        j += 1
    return types.SimpleNamespace(path=path, line=found[0], end=j, kind=found[1], lines=lines[i:j])


def declares(path, name):
    """Whether the file declares that name by the rule."""
    r = read_challenge(source(path))
    return name in r.decls or name in r.instances


def read_decl(path, name):
    """The declaration `name` of the file `path`: its line, its last line, its kind, the lines of its statement
    and the lines of its proof (the first of which is what follows `:=` on the statement's last line)."""
    b = read_block(path, name)
    parts = split_top("\n".join(b.lines), ":=")
    k = 1
    while k < len(parts) and re.search(r"(?<![\w'])let(?![\w'])", parts[k - 1]):
        k += 1                                              # that `:=` is a let's
    if k >= len(parts):
        raise ValueError(f"{path}:{b.line}: {name} has no `:=` that ends its statement")
    statement = ":=".join(parts[:k]).rstrip().split("\n")
    proof = ":=".join(parts[k:]).split("\n")
    return types.SimpleNamespace(path=path, line=b.line, end=b.end, kind=b.kind, statement=statement,
                                 proof=proof, proof_line=b.line + len(statement) - 1)


# ---------------------------------------------------------------------------------------------------------------
# Where a declaration with no line of its own comes from, as text (T43).
#
# The export has names no file declares: Lean makes them from a declaration a file does have. The rules, each a
# reading of the name and of the text, none of them Lean's own elaboration:
#   field      `Owner.x` where Owner is a `structure`, `class` or `inductive` and a line of its text introduces `x`:
#              `x` among the words before the first `:` (after an opening bracket or `|`, if any).
#   instance   a name whose part `inst…` follows no declared owner: an `instance` line with no name of its own,
#              anywhere in the checkout, in the namespace the name gives. The words of the line's type (up to
#              `:=` or `where`, on that line) are the last part of each dotted word, capitalised, after the
#              notation of NOTATION is written out. A word is optional if it is undotted and begins in lower
#              case or is one letter (a variable), or if it is the last part of the namespace (Lean leaves that
#              out). The line spells the name **exactly** if the name is `inst` and the words in order, optional
#              ones in or out. It spells it **in order** if the first word follows `inst` and the other words
#              that are not optional occur in the name in that order, with other letters between: a name takes
#              in arguments the text leaves implicit (`Real`, `Forall`, `Cast`, a base ring), and those the
#              text cannot spell. In-order lines are looked at only when no line is exact, and of those only
#              the lines with the most words found in order are kept.

NOTATION = [(r"ℤ_\[[^\]]*\]", "PadicInt"), (r"ℚ_\[[^\]]*\]", "Padic"), ("ℝ", "Real"), ("ℂ", "Complex"), ("ℚ", "Rat"),
            ("ℤ", "Int"), ("ℕ", "Nat")]

_FIELD_WORD = re.compile(r"[^\s:(){}\[\],|⟨⟩]+")
_UNNAMED = re.compile(r"(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|scoped|local)\s+)*instance\b"
                      r"\s*(?:\(priority[^)]*\)\s*)?(?=[:(\[{])(.*)")


def field_line(lines, name):
    """The index of the line of a structure's, class's or inductive type's text that introduces `name`, or None."""
    for k, ln in enumerate(lines):
        segs = ln.split("|")[1:] if (k == 0 or ln.lstrip().startswith("|")) else [ln]
        for seg in segs:
            head = re.split(r"[:]", seg.strip().lstrip("([{⦃"), maxsplit=1)[0]
            head = re.split(r"[({\[]", head, maxsplit=1)[0] if not _FIELD_WORD.findall(head) else head
            if name in _FIELD_WORD.findall(re.split(r"[({\[]", head, maxsplit=1)[0]):
                return k
    return None


def instance_words(line, space=""):
    """The words of the type of an unnamed `instance` line, each with whether it is optional, by the rule above."""
    head = re.split(r":=|(?<![\w'])where(?![\w'])", _UNNAMED.match(line).group(1), maxsplit=1)[0]
    ty = split_top(head, ":")[-1]
    for pat, word in NOTATION:
        ty = re.sub(pat, f" {word} ", ty)
    last = space.rpartition(".")[2]
    out = []
    for w in re.findall(_IDENT, ty):
        part = w.split(".")[-1]
        out.append((part[:1].upper() + part[1:],
                    ("." not in w and (w[0].islower() or len(w) == 1)) or part == last))
    return out


def _spells(words, rest):
    """Whether `rest` is the words in order, optional ones in or out."""
    if not words:
        return rest == ""
    w, optional = words[0]
    return (rest.startswith(w) and _spells(words[1:], rest[len(w):])) or (optional and _spells(words[1:], rest))


def _in_order(words, rest):
    """How many of the words occur in `rest` in order, the first at its start; 0 if one that is not optional
    does not."""
    need = [w for w, optional in words if not optional]
    if not need or not rest.startswith(need[0]):
        return 0
    pos, n, first = 0, 0, True
    for w, optional in words:
        if optional and (first or len(w) == 1):                # a one-letter word would be found in any name
            continue
        k = 0 if first else rest.find(w, pos)
        if k < 0:
            if not optional:
                return 0
            continue
        first = False
        pos = k + len(w)
        n += 1
    return n


_UNNAMED_LINES = None
_UNNAMED_IN = {}


def _unnamed_in(path):
    """The unnamed instance lines of a file: (line number, namespace, text)."""
    if path not in _UNNAMED_IN:
        out, scopes = [], []
        for i, ln in enumerate(source(path).split("\n"), 1):
            m = re.match(r"namespace (\S+)", ln)
            if m:
                scopes.append(m.group(1))
            elif re.match(r"(noncomputable )?section\b", ln):
                scopes.append(None)
            elif re.match(r"end\b", ln):
                if scopes:
                    scopes.pop()
            elif _UNNAMED.match(ln):
                out.append((i, ".".join(x for x in scopes if x), ln))
        _UNNAMED_IN[path] = out
    return _UNNAMED_IN[path]


def instance_lines(name):
    """The unnamed instance lines of the checkout in the namespace of `name` whose first word follows `inst` in
    it: [(path, line, text, words)]."""
    global _UNNAMED_LINES
    if _UNNAMED_LINES is None:
        _UNNAMED_LINES = {}
        pat = r"^(@\[[^]]*\] *)*((noncomputable|scoped|local|private|protected) +)*instance( *\(priority[^)]*\))? *[:(\[{]"
        for row in _git("grep", "-n", "-E", pat, GLN_COMMIT, "--", "*.lean").split("\n"):
            if row:
                _, path, _, text = row.split(":", 3)
                need = [w for w, optional in instance_words(text) if not optional]
                if need:
                    _UNNAMED_LINES.setdefault(need[0], set()).add(path)
    space, _, last = name.rpartition(".")
    rest = last[4:]
    paths = sorted({p for k, ps in _UNNAMED_LINES.items() if rest.startswith(k) for p in ps})
    return [(path, i, ln, instance_words(ln, ns)) for path in paths for i, ns, ln in _unnamed_in(path)
            if ns == space]


def find_instance(name):
    """The unnamed instance lines of the checkout that spell `name` in its namespace: ("exactly" or "in order",
    [(path, line, text)]); (None, []) if no line does."""
    rest = name.rpartition(".")[2][4:]
    lines = instance_lines(name)
    exact = [(path, i, ln) for path, i, ln, words in lines if _spells(words, rest)]
    if exact:
        return "exactly", exact
    scored = [(_in_order(words, rest), path, i, ln) for path, i, ln, words in lines]
    best = max((x[0] for x in scored), default=0)
    return ("in order", [x[1:] for x in scored if x[0] == best]) if best else (None, [])


def defined_at(g, name):
    """The line of Challenge.lean where a qualified name is declared, by read_challenge's rule, or None."""
    d = g.challenge.decls.get(name)
    return d[0] if d else None


def verdict_accent(v):
    return {"pass": "green", "running": "amber", "no verdict": "grey"}.get(v, "red")


# ---------------------------------------------------------------------------------------------------------------
# Drawing: an anchored group, framed when a link opens it (proof-posters:linking-posters).

def anchored(c, anchor, x, y, w, h, accent, name=None):
    """Open a group with the id `anchor` around the box (x, y, w, h): the halo first, then what the caller draws.
    Close it with c.add('</g>')."""
    c.add(f'<g id="{anchor}">')
    c.add(lib.halo(x, y, w, h, accent))
    c.anchors.append(anchor)
    c.blocks.append((x, y, x + w, y + h, "node " + (name or anchor)))


def elbow(c, x0, y0, x1, y1, lane, accent, dash=None, sw=2):
    """An arrow from (x0, y0) to (x1, y1) by way of the horizontal lane at y = lane."""
    pts = [(x0, y0), (x0, lane), (x1, lane), (x1, y1)] if abs(x0 - x1) > 0.5 else [(x0, y0), (x1, y1)]
    c.arrow(pts, accent, dash=dash, sw=sw)


def bar(c, x, y, w, h, parts, total=None):
    """A stacked bar: parts is a list of (value, accent). Returns the x after each part."""
    total = total or sum(v for v, _ in parts)
    cx, xs = x, []
    for v, acc in parts:
        pw = w * v / total
        c.add(f'<rect x="{cx:.1f}" y="{y:.1f}" width="{pw:.1f}" height="{h}" {lib.fs(acc + "-t", acc)} '
              f'stroke-width="1.4"/>', y + h)
        cx += pw
        xs.append(cx)
    return xs


def fit(text, maxw, size):
    """A code run cut to maxw at `size`, with ` …` where cut (the mark of an abridged quotation)."""
    if lib.width(text, size, "m") <= maxw:
        return text
    while text and lib.width(text + " …", size, "m") > maxw:
        text = text[:-1]
    return text.rstrip() + " …"
