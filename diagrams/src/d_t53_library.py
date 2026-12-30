"""T53 — The library read: where the library's part of each first gate's statement is, in the library's sources.

T36 to T42 count the library's part of a statement by the first part of each name and quote none of it. Here the
sources of the library are read, at the revisions the checkout pins: Mathlib, Batteries and Lean itself. Each
declaration of the library needed to state a first gate is looked for in them as text (`tools/lean-deps/library.py`,
`lean-library.json`), and the poster draws how it was found, which directories of the library each statement
is written in, and, for the definitions the project's text refers to directly, the first sentence of the
library's own doc comment.

The doc comments are the library's words, quoted. Nothing is built: a declaration is placed by its name."""
import collections
import re

import gating
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "T53", "library"
W = 3000
G = 32

# The first gates in lean-gates.json's order, and the poster that reads each (T45 to T51).
READ_ON = {"ArtinAllFields.EF.heads": "T46", "ArthurParameters.ramanujan_conjecture_arthur_form": "T47",
           "ArthurParameters.generic_tempered_of_iwahori_fixed": "T48", "PCurvatureTheory.grothendieck": "T45",
           "MainClauses.ArithmeticGeometry.Ring.monodromy": "T49", "GaussianFoundations.Points.main": "T50",
           "AbelianMotives.shtukas": "T51"}
HOW = [("line", "green", "a line declares the name"),
       ("owner", "blue", "under a declared prefix of the name"),
       ("private", "grey", "private: the file is in the name"),
       ("additive", "grey", "made by `to_additive` from a declared name"),
       ("project", "amber", "the project's, counted as the library's"),
       ("none", "amber", "not found")]

# What lean-library.json says. For each first gate: the library's declarations needed to state it, then how many
# were found by each of HOW, in that order. A change means the file was rebuilt: re-read the poster.
COUNTS = {'ArtinAllFields.EF.heads': (9720, 2961, 6300, 50, 81, 0, 328),
          'ArthurParameters.ramanujan_conjecture_arthur_form': (5869, 1780, 3828, 27, 54, 0, 180),
          'ArthurParameters.generic_tempered_of_iwahori_fixed': (6080, 1857, 4034, 27, 26, 0, 136),
          'PCurvatureTheory.grothendieck': (1961, 669, 1227, 8, 14, 0, 43),
          'MainClauses.ArithmeticGeometry.Ring.monodromy': (6916, 2183, 4343, 68, 83, 0, 239),
          'GaussianFoundations.Points.main': (3091, 1014, 1965, 24, 23, 0, 65),
          'AbelianMotives.shtukas': (7489, 2332, 4704, 51, 78, 5, 319)}
# The directories the seven statements reach, as a hash of the matrix of band 2; and the largest for each gate.
DIRECTORIES = "d82468c2471c"
TOP = {"ArtinAllFields.EF.heads": "mathlib:Mathlib/Algebra",
       "ArthurParameters.ramanujan_conjecture_arthur_form": "mathlib:Mathlib/Algebra",
       "ArthurParameters.generic_tempered_of_iwahori_fixed": "mathlib:Mathlib/Algebra",
       "PCurvatureTheory.grothendieck": "mathlib:Mathlib/Algebra",
       "MainClauses.ArithmeticGeometry.Ring.monodromy": "mathlib:Mathlib/Algebra",
       "GaussianFoundations.Points.main": "mathlib:Mathlib/Algebra",
       "AbelianMotives.shtukas": "mathlib:Mathlib/Algebra"}
# The definitions the project's text refers to directly that a line declares: with a doc comment, without one;
# then instances on a line of their own, and theorems, which are not listed.
TOTALS = (432, 32, 330, 2)

VOCAB = ("def", "inductive", "opaque", "axiom")
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z`(\[$])")
CUT = 230


def sentence(doc):
    """The first sentence of a doc comment, markup marks not drawn; cut at CUT characters with ` …`."""
    s = SENTENCE.split(doc.strip())[0]
    s = s.replace("**", "").replace("[[", "[ [")
    if s.count("`") % 2:
        s = s.replace("`", "")
    if len(s) > CUT:
        s = s[:CUT].rsplit(" ", 1)[0] + " …"
        if s.count("`") % 2:
            s = s.replace("`", "")
    return s


def read(g):
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    a = gln.load_library(g, GA)
    gates = a["first_gates"]
    counts = {n: (a["gates"][n]["all"],) + tuple(a["gates"][n]["how"].get(h, 0) for h, _, _ in HOW) for n in gates}
    dirs = sorted({d for n in gates for d in a["gates"][n]["by_directory"]})
    matrix = {d: [a["gates"][n]["by_directory"].get(d, 0) for n in gates] for d in dirs}
    used = collections.defaultdict(list)
    for n in gates:
        for nm in a["gates"][n]["direct"]:
            used[nm].append(n)
    D = a["declarations"]
    own = [nm for nm in sorted(used) if D[nm]["how"] == "line"]
    vocab = [nm for nm in own if D[nm]["kind"] in VOCAB and not D[nm]["keyword"].startswith("instance")]
    totals = (sum(bool(D[nm].get("doc")) for nm in vocab), sum(not D[nm].get("doc") for nm in vocab),
              sum(D[nm]["keyword"].startswith("instance") for nm in own),
              sum(D[nm]["kind"] not in VOCAB and not D[nm]["keyword"].startswith("instance") for nm in own))
    return a, gates, counts, dirs, matrix, used, vocab, totals


def check(gates, counts, dirs, matrix, totals):
    bad = []
    if list(READ_ON) != gates:
        bad.append(f"the first gates are {gates}, READ_ON lists {list(READ_ON)}")
    if counts != COUNTS:
        bad.append(f"the library's declarations under each gate and how they were found are {counts}; COUNTS says "
                   f"{COUNTS}")
    digest = gating.digest([f"{d} {matrix[d]}" for d in dirs])
    top = {n: max(dirs, key=lambda d: (matrix[d][i], d)) for i, n in enumerate(gates)}
    if digest != DIRECTORIES or top != TOP:
        bad.append(f"the directories reached hash to {digest} and the largest for each gate are {top}; DIRECTORIES "
                   f"says {DIRECTORIES}, TOP {TOP}")
    if totals != TOTALS:
        bad.append(f"the definitions referred to directly (with a doc comment, without, instances, theorems) are "
                   f"{totals}; TOTALS says {TOTALS}")
    if bad:
        raise ValueError("T53: " + "; ".join(bad) + ": src/lean-library.json was rebuilt; re-read the poster")


def build():
    g = gln.load()
    a, gates, counts, dirs, matrix, used, vocab, totals = read(g)
    check(gates, counts, dirs, matrix, totals)
    D, S = a["declarations"], a["sources"]
    n_doc, n_nodoc, n_inst, n_thm = totals
    all_n = sum(c[0] for c in counts.values())
    found = sum(sum(c[1:5]) for c in counts.values())
    c = Canvas(ID, "The library read: where the library's part of each statement is, in the library's sources",
               "`T36` to `T42` count the library's part of a statement by the first part of each name and quote "
               "none of it. Here the library's sources are read, at the revisions the checkout pins: Mathlib at "
               f"{gln.short(S['mathlib']['rev'])}, Batteries at {gln.short(S['batteries']['rev'])}, Lean at "
               f"{gln.short(S['lean4']['rev'])} (`{a['toolchain']}`). **Band 1**: for each of the seven first "
               "gates, how each declaration of the library needed to state it is found in those sources. **Band "
               "2**: which directories of the library each statement is written in. **Band 3**: the "
               f"{num(n_doc)} definitions the project's text refers to directly that the library documents, each "
               "with the first sentence of its doc comment, **in the library's words**. A declaration is placed "
               "by its name, as text. " + gln.NOT_BUILT,
               W, f"Which declarations: `diagrams/src/lean-gates.json`. Where they are and what the library says "
               "of them: `diagrams/src/lean-library.json`, written by `tools/lean-deps/library.py` from the "
               f"sources of the {len(S)} packages at the revisions of the checkout's `lake-manifest.json` and "
               f"`lean-toolchain`, {gln.LEXICAL}. The doc comments are Mathlib's, Batteries' and Lean's, under "
               "their Apache-2.0 licences.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}; mathlib4 at "
               f"{gln.short(S['mathlib']['rev'])}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: how found
    y += c.heading(X0, y, "1. How the library's declarations are found in its sources")
    y += c.para(X0, y, WW, "A row is a first gate, with the poster that reads it. The bar is every declaration "
                "of the library needed to state the gate (`T35` says what that means), by the first rule that "
                "finds it: a line of a source file declares the name; a line declares a proper prefix of it (a "
                "structure's field or projection, a constructor, a recursor, a generated proof); the name is "
                "private and carries its file; the name is the additive spelling of one declared under "
                f"`to_additive`. In all {num(found)} of {num(all_n)} are placed "
                f"({100 * found / all_n:.1f} in 100).", 13.5, "muted") + 16
    NW, BW = 760, WW - 760 - 760
    top = max(cn[0] for cn in counts.values())
    for n in gates:
        cn = counts[n]
        c.text(X0, y + 17, f"`{READ_ON[n]}`  `{n}`", 13.5, "ink")
        x = X0 + NW
        for (h, acc, _), k in zip(HOW, cn[1:]):
            w = BW * k / top
            if k:
                c.rect(x, y + 3, w, 20, acc, rx=2, sw=1.2)
            x += w
        placed = sum(cn[1:5])
        c.text(x + 12, y + 17, f"**{num(cn[0])}** · {num(cn[1])} on a line · {num(cn[2])} under a prefix · "
               f"{num(cn[3] + cn[4])} private or additive · {num(cn[0] - placed)} not placed", 13, "muted")
        y += 32
    y += 6
    c.legend(X0, y, [("box", "green", "a line declares the name"), ("box", "blue", "a line declares a prefix"),
                     ("box", "grey", "private, or additive"), ("box", "amber", "not placed")], title="Found by")
    y = c.ymax + 34

    # ---- band 2: directories
    y += c.heading(X0, y, f"2. The {len(dirs)} directories of the library the seven statements are written in")
    y += c.para(X0, y, WW, "A row is a directory of a package: the first two parts of the path of the file a "
                "declaration is placed in. A column is a first gate, headed by the poster that reads it. A cell "
                "is how many declarations of the library needed to state the gate are placed there; the largest "
                "of a column is bold. The declarations not placed are in no row.", 13.5, "muted") + 14
    PK = {"mathlib": "Mathlib", "lean4": "Lean", "batteries": "Batteries"}
    cols = [("package", 150), ("directory", 420, {"mono": True})] + \
           [(f"`{READ_ON[n]}`", 150, {"align": "right"}) for n in gates] + [("in all", 150, {"align": "right"})]
    order = sorted(dirs, key=lambda d: (-sum(matrix[d]), d))
    best = {i: max(matrix[d][i] for d in dirs) for i in range(len(gates))}
    rows = []
    for d in order:
        pkg, path = d.split(":")
        rows.append([PK[pkg], path] + [("" if not v else f"**{num(v)}**" if v == best[i] else num(v))
                                       for i, v in enumerate(matrix[d])] + [num(sum(matrix[d]))])
    y += c.table(X0, y, cols, rows) + 34

    # ---- band 3: the vocabulary
    y += c.heading(X0, y, f"3. The library's definitions the project's text refers to: {num(n_doc)} with the "
                   "library's own account of them")
    y += c.para(X0, y, WW, "A definition, structure or class of the library that the gate, or a declaration of "
                "the project needed to state it, refers to directly, and that a line of the library's sources "
                "declares. Under each name: its file and line (linked at the pinned revision), the posters that "
                "read the gates that use it, and **the first sentence of its doc comment, quoted from the "
                "library**; a sentence longer than the row is cut and ends ` …`. By directory, then by name. "
                f"{num(n_nodoc)} more have no doc comment and are named after the list; the {num(n_inst)} "
                f"instances and {num(n_thm)} theorems referred to directly are not listed.", 13.5, "muted") + 16
    CW = (WW - G) / 2
    items = []      # (group, name)
    for nm in vocab:
        d = D[nm]
        if d.get("doc"):
            rel = d["file"][len(S[d["package"]]["root"]):]
            items.append((PK[d["package"]] + " · " + "/".join(rel.split("/")[:2]).removesuffix(".lean"), nm))
    items.sort()

    def row(nm, x, y, draw):
        d = D[nm]
        rel = d["file"][len(S[d["package"]]["root"]):]
        who = " ".join(f"`{READ_ON[n]}`" for n in used[nm])
        text = sentence(d["doc"])
        h = c.para(0, 0, CW - 16, text, 13, draw=False)
        if draw:
            ok = re.fullmatch(r"[A-Za-z_][\w.-]*", nm) and nm not in ("t", "d")
            if ok:
                gln.anchored(c, nm, x - 6, y, CW, 22 + h + 6, "grey", name=nm)
            c.add(lib.render_line(x, y + 14, [(gln.fit(nm, CW * 0.42, 13.5), "mb",
                                               "@" + gln.library_url(a, d["package"], d["file"], d["line"]))],
                                  13.5, "ink"))
            c.text(x + CW * 0.44, y + 14, f"`{d['keyword']}` · {gln.fit(rel, CW * 0.36, 12)}:{d['line']} · "
                   + who, 12, "muted")
            c.para(x + 16, y + 20, CW - 16, text, 13, "ink")
            if ok:
                c.add("</g>")
        return 22 + h + 10

    heights = []
    last = None
    for grp, nm in items:
        heights.append((28 if grp != last else 0) + row(nm, 0, 0, False))
        last = grp
    half, acc, split = sum(heights) / 2, 0, len(items)
    for i, hh in enumerate(heights):
        if acc >= half:
            split = i
            break
        acc += hh
    y0, bottom = y, y
    for col, part in enumerate((items[:split], items[split:])):
        x, yy, last = X0 + col * (CW + G), y0, None
        for grp, nm in part:
            if grp != last:
                c.text(x, yy + 16, f"**{grp}**", 13.5, "muted")
                yy += 28
                last = grp
            yy += row(nm, x, yy, True)
        bottom = max(bottom, yy)
    y = bottom + 10
    bare = [nm for nm in vocab if not D[nm].get("doc")]
    y += c.para(X0, y, WW, f"**Declared on a line with no doc comment above it ({num(len(bare))}):** "
                + " · ".join(f"`{nm}`" for nm in bare), 13, "muted") + 30

    # ---- band 4: how to read
    y += c.heading(X0, y, "4. How to read this")
    third = (WW - 2 * G) / 3
    tag = a["mathlib_tag"]
    project = sum(cn[5] for cn in counts.values())
    notes = [
        ("What is read, and how", "grey", [
            f"The sources of the {len(S)} packages the checkout's `lake-manifest.json` and `lean-toolchain` pin "
            "were fetched at those revisions and read as text; the build fails if the file was read at others. "
            "Only a package's library directories are read, not its tests.",
            "A name is looked for by the rules of band 1, in that order. A line declares a name when it starts, "
            "after attributes and modifiers, with a declaration keyword and the name, under the namespaces open "
            "there; an instance with no name is given the name Lean would make from the words of its type.",
            f"The page says the library is Mathlib at its tag `{tag['tag']}`; `git ls-remote` gave "
            f"{gln.short(tag['commit'])} for that tag when the file was made, which is the revision the "
            "checkout pins.",
        ]),
        ("Whose words", "green", [
            "The sentences of band 3 are the library's: the doc comment that ends just above the declaring "
            "line, its first sentence, with emphasis marks not drawn. They say what the library's authors say "
            "a definition is. The poster adds nothing to them.",
            "A code run on `T45` to `T51` that is one of these names links to its row here: where a reading "
            "there takes a name of the library as it stands, this is what the library says of it.",
        ]),
        ("What this does not say", "amber", [
            "Placing is by name. A declaration under a prefix is put at the prefix's line, which need not be "
            "the line that makes it; a name made by a macro or another attribute, or an instance whose name "
            "the rule does not work out, is not found. Mathlib's own table for `to_additive` is longer than "
            "the one used here.",
            f"{num(project)} of the declarations counted as the library's are the project's by their names: "
            "proofs Lean generated under an instance of the project it named itself, which the export's rule "
            "for telling the two apart takes for the library's (`T43`).",
            "A doc comment is not a definition, and its first sentence less so. The definitions themselves "
            "are one click away and are not read here; nor is any proof.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
