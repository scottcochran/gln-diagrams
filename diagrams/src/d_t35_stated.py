"""T35 — Below the first step: every declaration of the project it takes to state each first gate.

T33 opens the names in the gates' statements one step. Here the seven first gates are followed all the way down:
each declaration of the project needed to state the gate (`lean-gates.json`, the `tree` of each first gate), drawn
as an outline under the declaration one step nearer that refers to it. The build fails if the declarations, their
steps or their places differ from what is recorded here."""
import math

import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T35", "stated"

W = 3000
G = 32
ROWS_PER_COLUMN = 48    # a band has as many columns, up to four, as keep a column near this many rows

# Each first gate: the declarations of the project needed to state it, and the steps they reach.
UNDER = {
    "ArtinAllFields.EF.heads":
        (208, 7),
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        (66, 7),
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        (57, 6),
    "PCurvatureTheory.grothendieck":
        (5, 5),
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        (295, 8),
    "GaussianFoundations.Points.main":
        (166, 10),
    "AbelianMotives.shtukas":
        (301, 9),
}
# How many of them are at each step, from the first.
LEVELS = {
    "ArtinAllFields.EF.heads":
        [2, 13, 45, 59, 52, 25, 12],
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        [1, 6, 8, 24, 18, 5, 4],
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        [1, 6, 29, 14, 3, 4],
    "PCurvatureTheory.grothendieck":
        [1, 1, 1, 1, 1],
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        [2, 15, 113, 114, 23, 18, 7, 3],
    "GaussianFoundations.Points.main":
        [3, 22, 14, 14, 10, 20, 30, 16, 32, 5],
    "AbelianMotives.shtukas":
        [1, 16, 72, 62, 37, 23, 33, 30, 27],
}
# The first twelve characters of the sha256 of the rows drawn (step, name, from, where, needs), in the tree's order.
GATES = {
    "ArtinAllFields.EF.heads":
        "f64dbabfcbb6",
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        "4d41064b1fd5",
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        "d68b725e5de1",
    "PCurvatureTheory.grothendieck":
        "6c73fe278e1e",
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        "e484e9d7937e",
    "GaussianFoundations.Points.main":
        "93e7ad1bdee9",
    "AbelianMotives.shtukas":
        "1783db7e3ac1",
}
# How many of them a file declares under their own name, by the text rule.
PLACED = {
    "ArtinAllFields.EF.heads":
        132,
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        31,
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        29,
    "PCurvatureTheory.grothendieck":
        3,
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        57,
    "GaussianFoundations.Points.main":
        60,
    "AbelianMotives.shtukas":
        143,
}
# Of the references drawn between two declarations whose text is read (the gate's statement included): how many,
# and in how many the text of the one nearer the gate names the other.
CITED = {
    "ArtinAllFields.EF.heads":
        (132, 111),
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        (31, 29),
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        (29, 27),
    "PCurvatureTheory.grothendieck":
        (3, 3),
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        (54, 45),
    "GaussianFoundations.Points.main":
        (45, 37),
    "AbelianMotives.shtukas":
        (122, 97),
}


def read(g, A, GA):
    at, before = gating.where(A)
    first = tracing.first_gates(A)
    out = []
    for nm in GA["first_gates"]:
        rows = GA["gates"][nm]["tree"]
        d = gln.read_decl(at[nm], nm)
        text = {nm: "\n".join(d.statement).split(":", 1)[-1]}
        block = {}
        for r in rows:
            f = r["where"]
            if f not in ("several", "unplaced") and gln.declares(f, r["name"]):
                block[r["name"]] = gln.read_block(f, r["name"])
                text[r["name"]] = "\n".join(block[r["name"]].lines)
        kids = {}
        for r in rows:
            kids.setdefault(r["from"], []).append(r)
        order = []

        def walk(name):
            for r in sorted(kids.get(name, []), key=lambda r: (-r["needs"], r["name"])):
                order.append(r)
                walk(r["name"])
        walk(nm)
        if len(order) != len(rows):
            raise ValueError(f"T35: the tree of {nm} in lean-gates.json does not hang together: {len(order)} of "
                             f"{len(rows)} declarations are reached from the gate")
        both = [(r["from"], r["name"]) for r in order if r["from"] in text and r["name"] in text]
        named = sum(1 for a, b in both if gating.word(b).search(text[a]))
        theorems = [t for t, tr in A["traces"].items()
                    if [c["name"] for c in tr["gates"]["chain"] if not c["name"].startswith(gln.NS + ".")][0] == nm]
        out.append((nm, d, order, block, (len(both), named), theorems, before[nm]))
    return out


def check(GA, bands):
    under = {nm: (len(order), max(r["step"] for r in order)) for nm, _, order, *_ in bands}
    levels = {nm: [sum(1 for r in order if r["step"] == k) for k in range(1, under[nm][1] + 1)]
              for nm, _, order, *_ in bands}
    digests = {nm: gating.digest([f"{r['step']} {r['name']} {r['from']} {r['where']} {r['needs']}" for r in order])
               for nm, _, order, *_ in bands}
    placed = {nm: len(block) for nm, _, _, block, *_ in bands}
    cited = {nm: c for nm, _, _, _, c, *_ in bands}
    for name, got, want in (("UNDER", under, UNDER), ("LEVELS", levels, LEVELS), ("GATES", digests, GATES),
                            ("PLACED", placed, PLACED), ("CITED", cited, CITED)):
        if got != want or list(got) != list(want):
            diff = [n for n in list(got) + [k for k in want if k not in got] if got.get(n) != want.get(n)]
            raise ValueError(f"T35: for {diff}, the trees now give {[got.get(n) for n in diff]}, {name} says "
                             f"{[want.get(n) for n in diff]}: re-read their bands")
    for nm, _, order, *_ in bands:
        s = GA["gates"][nm]["to_state"]
        if len(order) != s["project"] or levels[nm] != [lv["project"] for lv in s["levels"]][:len(levels[nm])] \
                or any(lv["project"] for lv in s["levels"][len(levels[nm]):]):
            raise ValueError(f"T35: the tree of {nm} and its count in lean-gates.json disagree; T33 draws the count")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    bands = read(g, A, GA)
    check(GA, bands)
    IDS = tracing.ids(g)
    total = sum(len(o) for _, _, o, *_ in bands)
    c = Canvas(ID, f"Below the first step: the {num(total)} declarations of the project it takes to state the "
               f"{len(bands)} first gates",
               "`T33` opens the names in a gate's statement one step. Here each first gate is followed to the "
               "bottom of the project: every declaration of the project needed to state it, as an outline. A "
               "declaration sits under the one a step nearer the gate that refers to it; where several do, under "
               "the one that comes first in the export, so **the outline is a spanning tree of the references, "
               "not all of them**. The number after a name is how many declarations of the project it takes to "
               "state that declaration in turn. The library's declarations are counted, not drawn. "
               + gln.NOT_BUILT,
               W, "Which declarations are needed, at which step and under which: `diagrams/src/lean-gates.json`, "
               "read from the export by `tools/lean-deps/gates.py`. Where each is declared and its keyword: the "
               f"files of `{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S, LEAD, IND = 11.5, 17, 12

    for b, (nm, d, order, block, (n_both, n_named), theorems, rng) in enumerate(bands, 1):
        s = GA["gates"][nm]["to_state"]
        steps = max(r["step"] for r in order)
        y += c.heading(X0, y, f"{b}. {nm}: {num(len(order))} declarations of the project, {steps} steps")
        who = " ".join(f"`{IDS[t]}`" for t in theorems[:6]) + (f" and {len(theorems) - 6} more"
                                                               if len(theorems) > 6 else "")
        y += c.para(X0, y, WW, f"The first gate under {len(theorems)} "
                    + ("theorem" if len(theorems) == 1 else "theorems") + f" ({who}); it stands before "
                    f"{gating.stands_before(rng)} declarations. " + gating.to_state(s)
                    + f" The project's are all within {steps} steps; the library's go on to step {s['depth']}. "
                    f"{len(block)} of the {len(order)} are declared in a file under their own name; of the "
                    f"{n_both} references drawn between two texts read, the text nearer the gate names the other "
                    f"in {n_named}.", 13, "muted") + 8
        gating.well(c, X0, y, WW, len(d.statement), lead=19)
        gating.quote(c, X0 + 12, y + 16, d.path, d.line, d.statement, WW - 24)
        y += len(d.statement) * 19 + 8 + 20
        # the steps
        counts = [sum(1 for r in order if r["step"] == k) for k in range(1, steps + 1)]
        top = max(max(GA["gates"][n]["to_state"]["levels"][k]["project"] for k in range(10)
                      if k < len(GA["gates"][n]["to_state"]["levels"])) for n, *_ in bands)
        c.text(X0, y + 12, "at step", 12, "muted")
        sx = X0 + 70
        for k, v in enumerate(counts, 1):
            bw = max(2.0, 220 * v / top)
            c.text(sx, y + 12, str(k), 12, "muted")
            gln.bar(c, sx + 18, y, bw, 15, [(v, "blue")])
            c.text(sx + 18 + bw + 6, y + 12, str(v), 12, "ink")
            sx += 18 + bw + 6 + lib.text_width(str(v), 12) + 22
        y += 32
        # the outline
        ncol = max(1, min(4, math.ceil(len(order) / ROWS_PER_COLUMN)))
        per = math.ceil(len(order) / ncol)
        cw = (WW - (ncol - 1) * G) / ncol if ncol == 4 else (WW - 3 * G) / 4
        for i, r in enumerate(order):
            col, row = divmod(i, per)
            x = X0 + col * (cw + G) + (r["step"] - 1) * IND
            ry = y + row * LEAD + 12
            if col and row == 0 and r["step"] > 1:
                c.text(X0 + col * (cw + G), ry - LEAD + 2, f"(continued, under `{gln.fit(r['from'], cw - 140, 11)}`)",
                       10.5, "faint")
            bl = block.get(r["name"])
            num_w = 46
            maxw = cw - (r["step"] - 1) * IND - num_w - (62 if bl else 0)
            if bl:
                c.add(lib.render_line(x, ry, [(gln.fit(r["name"], maxw, S), "m", "@" + gln.url(bl.path, bl.line))],
                                      S, "ink"))
                c.text(X0 + col * (cw + G) + cw - num_w - 6, ry, bl.kind, 10.5, "faint", anchor="end")
            else:
                c.add(lib.render_line(x, ry, [(gln.fit(r["name"], maxw, S), "m", None)], S, "muted"))
            c.text(X0 + col * (cw + G) + cw, ry, num(r["needs"]), 11, "muted", anchor="end")
        y += per * LEAD + (LEAD if ncol > 1 else 0) + 30

    # ---- how to read
    y += c.heading(X0, y, f"{len(bands) + 1}. How to read these")
    third = (WW - 2 * G) / 3
    n_placed = sum(len(bl) for _, _, _, bl, *_ in bands)
    n_both = sum(cc[0] for _, _, _, _, cc, *_ in bands)
    n_named = sum(cc[1] for _, _, _, _, cc, *_ in bands)
    deep = max(bands, key=lambda x: max(r["step"] for r in x[2]))
    notes = [
        ("An outline, not the graph", "grey", [
            "A declaration is **needed to state** a gate by `T33`'s definition: types are followed everywhere, "
            "values everywhere but under theorems. Its **step** is the least number of such references from the "
            "gate. It is drawn once, indented by its step, under one declaration a step nearer that refers to it.",
            "Other declarations may refer to it as well; those references are not drawn. The order under a "
            "declaration is by the number at the right, largest first, then by name.",
        ]),
        ("What the names are", "amber", [
            f"Of the {num(total)} declarations drawn, {num(n_placed)} are declared in a file under their own name "
            "and link to that line, with their keyword. The others, in grey, are names the export has and no file "
            "declares by the text rule; that they are fields, constructors, instances and generated proofs is the "
            "poster's reading of their names.",
            f"The project's part of every statement ends within {max(r['step'] for r in deep[2])} steps "
            f"(`{deep[0].split('.')[-1]}`); below that a statement is written in the library alone.",
        ]),
        ("Text and export", "green", [
            "The outline is the export's. The text is read only to place a declaration and to ask whether the "
            "declaration above it names it: a word whose last part is the last part of its name.",
            f"Of the {num(n_both)} references drawn between two declarations whose text is read, the text names "
            f"the other in {num(n_named)}. The rest are references the text does not spell out; the poster does "
            "not say how they arise.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
