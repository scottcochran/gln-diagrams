"""F2 — The challenge: what `comparator.json` asks to be proved, and what `Challenge.lean` is made of.

The challenge is two files. `comparator.json` names the theorems the solution must prove; `Challenge.lean` states
them, with `sorry`, on top of Mathlib alone, and so has to define everything their statements use. This poster
counts both: the names by kind and by namespace, the challenge file's declarations by keyword, and where in the
file the theorems of `Results` stand. The build fails if a count or a ranking differs from what is recorded here."""
import collections
import re

import gln
import lib
from gln import at, num
from lib import Canvas

ID, SLUG = "F2", "challenge"

W = 2800
G = 32
N_NAMES = 3858
COUNTS = {"Results": 29, "written": 492, "generated": 3337}
N_ROOTS = 57
TOP = ["MainClauses", "GaussianFoundations", "PadicHodge", "PeriodRingTheory", "SectionsAndComplements",
       "GeneralLinearForms", "EtaleCohomologyTheory", "FontaineMazurTheory", "ShtukaTheory",
       "AutomorphicRepresentationsGL", "WeilDeligneTheory", "ReciprocityAllWeights"]
KINDS = {"def": 3367, "structure": 689, "theorem": 438, "abbrev": 377, "instance": 299, "class": 44, "lemma": 10,
         "inductive": 6}
TOTALS = {"lines": 37779, "new_file": 643, "sorry": 516, "first_results_line": 37619}
GENERATED = re.compile(r"\._proof_\d+$")


def ranked(counter):
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))


def read(g):
    names, ch = g.names, g.challenge
    kind = lambda n: "Results" if n.startswith(gln.NS + ".") else ("generated" if GENERATED.search(n) else "written")
    counts = collections.Counter(kind(n) for n in names)
    roots = collections.Counter(n.split(".")[0] for n in names)
    gen = collections.Counter(n.split(".")[0] for n in names if kind(n) == "generated")
    first = next(i for i, ln in enumerate(ch.lines, 1) if ln.startswith(f"namespace {gln.NS}"))
    totals = {"lines": ch.n_lines, "new_file": len(ch.new_files), "sorry": ch.sorries, "first_results_line": first}
    return counts, roots, gen, totals


def check(g, counts, roots, totals):
    if len(g.names) != N_NAMES or dict(counts) != COUNTS:
        raise ValueError(f"F2: comparator.json names {len(g.names)} theorems, {dict(counts)}; N_NAMES and COUNTS say "
                         f"{N_NAMES}, {COUNTS}")
    if len(roots) != N_ROOTS or [k for k, _ in ranked(roots)[:len(TOP)]] != TOP:
        raise ValueError(f"F2: {len(roots)} first components, the largest {[k for k, _ in ranked(roots)[:len(TOP)]]}; "
                         f"N_ROOTS and TOP say {N_ROOTS}, {TOP}")
    if g.challenge.kinds != KINDS:
        raise ValueError(f"F2: Challenge.lean's declarations by keyword are {g.challenge.kinds}, KINDS says {KINDS}")
    if totals != TOTALS:
        raise ValueError(f"F2: Challenge.lean gives {totals}, TOTALS says {TOTALS}")
    if g.challenge.imports != ["Mathlib"]:
        raise ValueError(f"F2: Challenge.lean imports {g.challenge.imports}; the poster says Mathlib alone")
    if g.challenge.sorries <= counts["Results"] + counts["written"] - 10 or g.challenge.sorries > N_NAMES:
        raise ValueError("F2: the count of `sorry` no longer lies between the written theorems and the names; "
                         "re-read the card on what `sorry` stands for")


def hbars(c, x, y, w, items, total, accent, label_w=210, size=13.5, row=26):
    """Horizontal bars: (label, value) rows, each bar's length its share of the largest value."""
    top = max(v for _, v in items)
    bw = w - label_w - 150
    for i, (k, v) in enumerate(items):
        yy = y + i * row
        c.text(x, yy + 15, f"`{k}`", size, "ink")
        c.add(f'<rect x="{x + label_w:.1f}" y="{yy + 3:.1f}" width="{max(bw * v / top, 1.5):.1f}" height="16" rx="3" '
              f'{lib.fs(accent + "-t", accent)} stroke-width="1.4"/>', yy + 19)
        c.text(x + label_w + bw * v / top + 10, yy + 15, f"{num(v)} · {100 * v / total:.1f}%", size, "muted")
    return len(items) * row


def build():
    g = gln.load()
    counts, roots, gen, totals = read(g)
    check(g, counts, roots, totals)
    ch, n = g.challenge, len(g.names)
    n_decl = sum(ch.kinds.values())
    aux = n - counts["Results"]
    c = Canvas(ID, f"The challenge: the {num(n)} theorems `comparator.json` asks for, and the {num(ch.n_lines)} "
               "lines of `Challenge.lean` that say what they mean",
               "A comparator challenge is two files. `comparator.json` names the theorems a solution must prove "
               f"and the axioms it may use ({', '.join(f'`{a}`' for a in g.comparator['permitted_axioms'])}); "
               "`Challenge.lean` states each of them with `sorry`, importing only Mathlib, so that everything a "
               "statement uses beyond Mathlib is defined in that one file. **What the theorems say is therefore "
               f"what this file's definitions say**: {num(totals['first_results_line'] - 1)} of its "
               f"{num(ch.n_lines)} lines come before the first theorem of `Results`. **Left**: the names by kind and "
               "by the first component of the name. **Right**: the challenge file's declarations by keyword, and "
               "where the theorems of `Results` stand in it. The counts of names are exact; those of the file are "
               f"{gln.LEXICAL}. " + gln.NOT_BUILT,
               W, f"`{gln.REPO}` at {gln.short(g.commit)} (`comparator.json`, `Challenge.lean`). Every count is the "
               "diagram's own; the kinds of name are the diagram's own grouping.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    half = (WW - G) / 2
    XR = X0 + half + G
    y0 = c.y

    # ---- left: comparator.json
    y = y0 + c.heading(X0, y0, f"`comparator.json`: {num(n)} theorems to prove")
    parts = [(counts["Results"], "blue"), (counts["written"], "teal"), (counts["generated"], "grey")]
    gln.bar(c, X0, y, half, 30, parts)
    y += 44
    y += c.legend(X0, y, [("box", "blue", f"{counts['Results']} in namespace `Results`"),
                          ("box", "teal", f"{num(counts['written'])} auxiliary, written"),
                          ("box", "grey", f"{num(counts['generated'])} auxiliary, generated (`…._proof_N`)")],
                  title="Kinds", maxw=half) + 14
    y += c.card(X0, y, half, "", [
        f"**{counts['Results']} theorems of `Results`**: the statements a reader is meant to read; R1 draws them.",
        f"**{num(aux)} auxiliary theorems**, which the challenge's definitions depend on: a definition may hold a "
        "proof, and the challenge leaves each such proof to the solution. "
        f"{num(counts['generated'])} of them are proofs Lean generates inside a definition and names "
        f"`…._proof_N`; {num(counts['written'])} are theorems and instances written by name.",
        f"The solution module is `{g.comparator['solution_module']}`. Comparator accepts a solution in which each of "
        "these names has exactly the challenge's statement and uses only the permitted axioms.",
    ], accent="grey", size=13.5, tint=False) + 30
    y += c.heading(X0, y, f"The names by first component: {N_ROOTS} of them, the {len(TOP)} largest")
    shown = ranked(roots)[:len(TOP)]
    cols = [("First component of the name", 420), ("Theorems", 150), ("generated", 150), ("written", 150),
            ("Share of the names", half - 870)]
    rows = [[f"`{k}`", num(v), num(gen[k]), num(v - gen[k]), f"{100 * v / n:.1f}%"] for k, v in shown]
    rest = n - sum(v for _, v in shown)
    rest_gen = counts["generated"] - sum(gen[k] for k, _ in shown)
    rows.append([f"the other {N_ROOTS - len(TOP)}", num(rest), num(rest_gen), num(rest - rest_gen),
                 f"{100 * rest / n:.1f}%"])
    y += c.table(X0, y, cols, rows)
    yl = y

    # ---- right: Challenge.lean
    y = y0 + c.heading(XR, y0, f"`Challenge.lean`: {num(ch.n_lines)} lines, {num(n_decl)} declarations")
    first = totals["first_results_line"]
    gln.bar(c, XR, y, half, 30, [(first - 1, "violet"), (ch.n_lines - first + 1, "blue")])
    y += 44
    y += c.legend(XR, y, [("box", "violet", f"lines 1 to {num(first - 1)}: definitions, and the auxiliary theorems"),
                          ("box", "blue", f"lines {num(first)} to {num(ch.n_lines)}: the theorems of `Results`")],
                  title="Lines", maxw=half) + 22
    y += c.heading(XR, y, "Declarations by keyword", size=16)
    y += hbars(c, XR, y, half, ranked(ch.kinds), n_decl, "violet") + 24
    y += c.card(XR, y, half, "What the file is, by these counts", [
        f"It imports {', '.join(f'`{m}`' for m in ch.imports)} and nothing else: {at(gln.CHALLENGE, 1)}.",
        f"**{num(ch.kinds['def'] + ch.kinds['abbrev'] + ch.kinds['structure'] + ch.kinds['class'] + ch.kinds['inductive'])} "
        "definitions** (`def`, `abbrev`, `structure`, `class`, `inductive`) stand between Mathlib and the statements. "
        "A reader who wants to know what a theorem of `Results` says has these to read; no check on F1 reads them.",
        f"The word `sorry` occurs {num(ch.sorries)} times, and {num(counts['Results'] + counts['written'])} of the "
        "names are written by name: close, and not equal. The poster does not say which of those names has no "
        "`sorry` of its own. The generated proofs are inside definitions and have none.",
        f"The command `new_file` occurs {num(len(ch.new_files))} times. The file defines it itself, at "
        f"{at(gln.CHALLENGE, 14, 18, 'Challenge.lean:14-18')}, quoted below.",
    ], accent="grey", size=13.5, tint=False) + 22
    # the definition of new_file, quoted
    elab = next(i for i, ln in enumerate(ch.lines) if ln.startswith('elab "new_file"'))
    quote = [ch.lines[elab]]
    while ch.lines[elab + len(quote)].startswith(" "):
        quote.append(ch.lines[elab + len(quote)])
    ph = len(quote) * 19 + 22
    c.rect(XR, y, half, ph, "grey", fill_token="panel")
    c.blocks.append((XR, y, XR + half, y + ph, "panel new_file"))
    for i, ln in enumerate(quote):
        indent = len(ln) - len(ln.lstrip(" "))          # no-break spaces, so that the indentation is drawn
        c.add(lib.render_line(XR + 16, y + 26 + i * 19, [("\u00a0" * indent + ln[indent:], "m", None)], 13, "ink"))
    y += ph + 8
    c.text(XR, y + 14, f"Quoted from {at(gln.CHALLENGE, elab + 1, elab + len(quote))}. It resets the module's name "
           "and Lean's caches of generated lemmas and matchers.", 12.5, "muted")
    y += 30
    c.ymax = max(c.ymax, y, yl)
    return c
