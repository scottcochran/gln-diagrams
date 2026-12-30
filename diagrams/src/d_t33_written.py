"""T33 — What the gates are written in: the declarations each gate's statement mentions, opened one step.

T32 quotes the statements of fifteen gates and does not open the names in them. Here the export says which
declarations each of those statements refers to (`lean-gates.json`), and the files say what each of those is: for
a gate that states little but a name, the definitions it names are quoted; for the others, each declaration
mentioned is listed with its first line. The build fails if what a statement mentions, what it takes to state it,
or the text of a declaration opened differs from what is recorded here."""
import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T33", "written"

W = 3000
G = 32
OPEN_MAX = 3            # a gate that mentions at most this many declarations of the project has them quoted
QUOTE_MAX = 9           # at most this many lines of a declaration are quoted

# Each gate drawn, in T32's order: the declarations of the project its statement mentions, those of the library,
# how many of the project's are found in a file under their own name, how many of those the statement's text
# names, and the first twelve characters of the sha256 of the rows drawn (name, file, line, first line).
STATEMENTS = {
    "ArtinAllFields.EF.heads":
        (2, 1, 2, 2, "f67ca72de6fc"),
    "ArtinAllFields.EF.main_theorems_of_automorphyLifting_input":
        (3, 4, 3, 3, "65a891b6c3fa"),
    "ArtinSoluble.L.middleAt":
        (16, 0, 6, 4, "52519ba6086e"),
    "ArtinSoluble.L.Multivectors.exists_local":
        (14, 47, 13, 7, "3cb342b091c6"),
    "ArtinSoluble.L.BerkovichSpaces.exists_multivector":
        (8, 46, 8, 5, "f7c783a85179"),
    "ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates":
        (24, 186, 19, 11, "7e382e71d870"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors":
        (10, 97, 10, 5, "3e98101178e9"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors":
        (9, 97, 9, 3, "a32c26c643a8"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks":
        (29, 189, 24, 13, "db179b766b20"),
    "PCurvatureTheory.grothendieck":
        (1, 0, 1, 1, "ea53470070b0"),
    "GaussianFoundations.Points.main":
        (3, 1, 3, 3, "888e99517315"),
    "AbelianMotives.shtukas":
        (1, 0, 1, 1, "3f82231f50b1"),
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        (2, 3, 2, 2, "95d1fbbd235b"),
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        (1, 0, 1, 1, "c7d28fb6cfcf"),
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        (1, 0, 1, 1, "ab498a3bf42e"),
}
# What it takes to state each gate: declarations, the project's among them, the library's, steps deep.
UNDER = {
    "ArtinAllFields.EF.heads":
        (9928, 208, 9720, 22),
    "ArtinAllFields.EF.main_theorems_of_automorphyLifting_input":
        (10846, 471, 10375, 20),
    "ArtinSoluble.L.middleAt":
        (11333, 1073, 10260, 21),
    "ArtinSoluble.L.Multivectors.exists_local":
        (9597, 750, 8847, 20),
    "ArtinSoluble.L.BerkovichSpaces.exists_multivector":
        (9373, 659, 8714, 20),
    "ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates":
        (8467, 458, 8009, 20),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors":
        (9925, 930, 8995, 23),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors":
        (9246, 680, 8566, 23),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks":
        (9139, 681, 8458, 22),
    "PCurvatureTheory.grothendieck":
        (1966, 5, 1961, 15),
    "GaussianFoundations.Points.main":
        (3257, 166, 3091, 21),
    "AbelianMotives.shtukas":
        (7790, 301, 7489, 20),
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        (7211, 295, 6916, 21),
    "ArthurParameters.ramanujan_conjecture_arthur_form":
        (5935, 66, 5869, 17),
    "ArthurParameters.generic_tempered_of_iwahori_fixed":
        (6137, 57, 6080, 23),
}
# The declarations quoted in band 1: file, line, lines, sha256[:12] of the text.
DIRECT = {
    "ArtinAllFields.EF.Head":
        ("ArtinConjecture/AllFields/EveryField/Statement.lean", 4, 3, "2cf472417cac"),
    "ArtinGalois.Head.Main":
        ("ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean", 15, 5, "6a1a6c4ac88c"),
    "ArtinAllFields.EF.EveryFieldAutomorphy.Input":
        ("ArtinConjecture/AllFields/EveryField/Automorphy/Statement.lean", 22, 1, "04df3ec85a0d"),
    "PCurvatureTheory.Grothendieck":
        ("PCurvature/Statement.lean", 10, 6, "4c9cc145d56d"),
    "GaussianFoundations.Points.HardExampleExists":
        ("GaussianModel/RationalPoints/Statement/Examples.lean", 10, 1, "660587d28fd2"),
    "GaussianFoundations.Points.PointsAreZeros":
        ("GaussianModel/RationalPoints/Statement/Theorems.lean", 152, 4, "c2d4f295e8e8"),
    "GaussianFoundations.Points.ZerosArePoints":
        ("GaussianModel/RationalPoints/Statement/Theorems.lean", 157, 4, "ebefc223a934"),
    "AbelianMotives.Shtukas":
        ("Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean", 7, 2, "f6d6b3c2ceb4"),
    "MainClauses.ArithmeticGeometry.Ring.St_monodromy":
        ("Results/Clauses/PadicHodgeTheory/PeriodRings/Steps.lean", 46, 3, "ecbf4f3d250c"),
    "MainClauses.ArithmeticGeometry.Ring.St_words":
        ("Results/Clauses/PadicHodgeTheory/PeriodRings/Steps.lean", 29, 9, "377d278a26a1"),
    "ArthurParameters.ArthurRamanujanSplitReductive":
        ("GaussianModel/ArthurParameters/Statement/Reductive.lean", 83, 2, "9c7d30ce5fe6"),
    "ArthurParameters.GenericIwahoriTemperedness":
        ("GaussianModel/ArthurParameters/Statement/Ramified.lean", 55, 2, "dc2d96893212"),
}


def read(g, A, GA):
    first = tracing.first_gates(A)
    common = max(first, key=lambda k: (len(first[k]), k))
    names = [c["name"] for c in A["traces"][first[common][0]]["gates"]["chain"]]
    for t in g.theorems:
        nm = A["traces"][t.name]["gates"]["chain"][0]["name"]
        if nm not in names and not nm.startswith(gln.NS + "."):
            names.append(nm)
    at, before = gating.where(A)
    gates = []
    for nm in names:
        d = gln.read_decl(at[nm], nm)
        text = "\n".join(d.statement)
        rows = []
        for r in GA["gates"][nm]["mentions"]["project"]:
            f = r["where"]
            b = gln.read_block(f, r["name"]) if f not in ("several", "unplaced") and gln.declares(f, r["name"]) \
                else None
            rows.append((r, b, bool(gating.word(r["name"]).search(text.split(":", 1)[-1])) if b else False))
        gates.append((nm, d, rows))
    return gates, before


def summary(GA, gates):
    out = {}
    for nm, d, rows in gates:
        found = [(r, b, named) for r, b, named in rows if b]
        out[nm] = (len(rows), GA["gates"][nm]["mentions"]["library"], len(found),
                   sum(1 for _, _, named in found if named),
                   gating.digest([f"{r['name']} {b.path}:{b.line} {b.lines[0]}" for r, b, _ in found]))
    return out


def check(GA, gates):
    got = summary(GA, gates)
    if got != STATEMENTS or list(got) != list(STATEMENTS):
        diff = [n for n in list(got) + [k for k in STATEMENTS if k not in got] if got.get(n) != STATEMENTS.get(n)]
        raise ValueError(f"T33: what the statements of {diff} mention is now {[got.get(n) for n in diff]}, "
                         f"STATEMENTS says {[STATEMENTS.get(n) for n in diff]}: re-read their cards")
    under = {nm: tuple(GA["gates"][nm]["to_state"][k] for k in ("all", "project", "library", "depth"))
             for nm, _, _ in gates}
    if under != UNDER:
        diff = sorted(n for n in set(under) | set(UNDER) if under.get(n) != UNDER.get(n))
        raise ValueError(f"T33: what it takes to state {diff} is now {[under.get(n) for n in diff]}, UNDER says "
                         f"{[UNDER.get(n) for n in diff]}: re-read band 3")
    opened = {r["name"]: (b.path, b.line, len(b.lines), gating.digest(b.lines))
              for _, _, rows in gates if len(rows) <= OPEN_MAX for r, b, _ in rows if b}
    if opened != DIRECT:
        diff = sorted(n for n in set(opened) | set(DIRECT) if opened.get(n) != DIRECT.get(n))
        raise ValueError(f"T33: the declarations {diff} are now {[opened.get(n) for n in diff]}, DIRECT says "
                         f"{[DIRECT.get(n) for n in diff]}: re-read what band 1 quotes")
    for nm, _, rows in gates:
        if len(rows) <= OPEN_MAX and not all(b and named for _, b, named in rows):
            raise ValueError(f"T33: the statement of {nm} mentions {[r['name'] for r, _, _ in rows]} by the "
                             "export, and its text does not name each of them or a file does not declare one: "
                             "band 1 says the text and the export agree for these gates")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    gates, before = read(g, A, GA)
    check(GA, gates)
    opened = [x for x in gates if len(x[2]) <= OPEN_MAX]
    listed = [x for x in gates if len(x[2]) > OPEN_MAX]
    c = Canvas(ID, f"What the gates are written in: the declarations the {len(gates)} gate statements of T32 "
               "mention, opened one step",
               "`T32` quotes the statements of the gates and stops at the names in them. Here the export says "
               "which declarations each statement refers to, and the files say what those are. **Band 1**: the "
               f"{len(opened)} gates whose statement mentions at most {OPEN_MAX} declarations of the project, with "
               f"each of those quoted. **Band 2**: the other {len(listed)}, each declaration mentioned listed with "
               "its first line. **Band 3**: how many declarations must be read to state each gate, proofs left "
               "out. **The names inside the definitions quoted here are again not opened: this is one step, not a "
               "reading of what a statement means.** " + gln.NOT_BUILT,
               W, "What a statement mentions and what it takes to state it: `diagrams/src/lean-gates.json`, read "
               "from the export by `tools/lean-deps/gates.py`. What each declaration is: the files of "
               f"`{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S, LEAD = 12.5, 19

    # ---- band 1
    y += c.heading(X0, y, f"1. Gates that state little but a name: {len(opened)}, with the "
                   f"{sum(len(r) for _, _, r in opened)} declarations they mention")
    cw = (WW - G) / 2

    def opened_card(x, yy, nm, d, rows, draw=True):
        h = 16 + 22 + 22 + gating.well(c, 0, 0, 0, len(d.statement)) + 14 if not draw else 0
        if draw:
            c.add(lib.render_line(x + 16, yy + 28, [(gln.fit(nm, cw - 32, 15), "mb", None)], 15, "amber"))
            c.text(x + 16, yy + 50, f"stands before {gating.stands_before(before[nm])} declarations · "
                   + gln.at(d.path, d.line, text=f"{d.path}:{d.line}"), 12.5, "muted")
            gating.well(c, x + 16, yy + 60, cw - 32, len(d.statement))
            gating.quote(c, x + 28, yy + 76, d.path, d.line, d.statement, cw - 56)
            h = 16 + 22 + 22 + len(d.statement) * LEAD + 8 + 14
        for r, b, _ in rows:
            n = min(len(b.lines), QUOTE_MAX)
            more = len(b.lines) - n
            if draw:
                c.text(x + 16, yy + h + 14, f"`{b.kind}` **{r['name']}** · "
                       + gln.at(b.path, b.line, text=f"{b.path}:{b.line}") + f" · {len(b.lines)} "
                       + ("line" if len(b.lines) == 1 else "lines")
                       + (f", the first {n} quoted" if more else ""), 12.5, "ink")
                gating.well(c, x + 16, yy + h + 24, cw - 32, n)
                gating.quote(c, x + 28, yy + h + 40, b.path, b.line, b.lines[:n], cw - 56)
            h += 24 + n * LEAD + 8 + 14
        foot = c.para(x + 16, yy + h + 12, cw - 32, gating.to_state(GA["gates"][nm]["to_state"]), 12.5, "muted",
                      draw=draw)
        return h + foot + 14

    ys = [y, y]
    for nm, d, rows in opened:
        k = 0 if ys[0] <= ys[1] else 1
        x = X0 + k * (cw + G)
        h = opened_card(x, ys[k], nm, d, rows, draw=False)
        c.rect(x, ys[k], cw, h, "amber")
        opened_card(x, ys[k], nm, d, rows)
        ys[k] += h + 18
    y = max(ys) + 16

    # ---- band 2
    y += c.heading(X0, y, f"2. Gates that state something of their own: {len(listed)}, with what each mentions")
    ys = [y, y]
    NAME_W = 560
    for nm, d, rows in listed:
        k = 0 if ys[0] <= ys[1] else 1
        x = X0 + k * (cw + G)
        found = [(r, b, named) for r, b, named in rows if b]
        rest = [r["name"] for r, b, _ in rows if not b]
        m = GA["gates"][nm]["mentions"]
        body = [f"Its statement mentions {len(rows)} declarations of the project and {num(m['library'])} of the "
                f"library. {len(found)} of the project's are declared in a file under their own name; the text "
                f"of the statement names {sum(1 for _, _, n in found if n)} of them (marked ●)."]
        if rest:
            body.append(f"The other {len(rest)} are not declared under their own name by the text rule: "
                        + ", ".join(f"`{gln.fit(n, cw - 80, 12.5)}`" for n in rest) + ".")
        body.append(gating.to_state(GA["gates"][nm]["to_state"]))
        hb = sum(c.para(0, 0, cw - 32, s, 12.5, draw=False) + 6 for s in body)
        h = 16 + 22 + 22 + len(found) * LEAD + 16 + hb + 8
        c.rect(x, ys[k], cw, h, "blue")
        yy = ys[k]
        c.add(lib.render_line(x + 16, yy + 28, [(gln.fit(nm, cw - 32, 15), "mb", None)], 15, "blue"))
        c.text(x + 16, yy + 50, f"stands before {gating.stands_before(before[nm])} declarations · "
               + gln.at(d.path, d.line, text=f"{d.path}:{d.line}") + f" · statement of {len(d.statement)} "
               + ("line" if len(d.statement) == 1 else "lines") + " in `T32`", 12.5, "muted")
        ty = yy + 78
        for i, (r, b, named) in enumerate(found):
            ry = ty + i * LEAD
            if named:
                c.text(x + 16, ry, "●", 11, "blue")
            c.add(lib.render_line(x + 34, ry, [(gln.fit(r["name"], NAME_W - 12, 12), "m",
                                                "@" + gln.url(b.path, b.line))], 12, "ink"))
            c.add(lib.render_line(x + 34 + NAME_W, ry, [(gln.fit(b.lines[0], cw - 34 - NAME_W - 20, 12), "m", None)],
                                  12, "muted"))
        by = ty + len(found) * LEAD + 6
        for s in body:
            by += c.para(x + 16, by, cw - 32, s, 12.5, "muted") + 6
        ys[k] += h + 18
    y = max(ys) + 16

    # ---- band 3
    y += c.heading(X0, y, "3. To state a gate, and what it stands before")
    top = max(GA["gates"][nm]["to_state"]["all"] for nm, _, _ in gates)
    LW, BW = 900, 1100
    c.text(X0, y + 4, "gate", 12.5, "muted")
    c.text(X0 + LW, y + 4, "declarations needed to state it: the project's, the library's", 12.5, "muted")
    c.text(X0 + LW + BW + 330, y + 4, "steps deep", 12.5, "muted", anchor="end")
    c.text(X0 + LW + BW + 560, y + 4, "it stands before", 12.5, "muted", anchor="end")
    y += 22
    for nm, d, rows in gates:
        s = GA["gates"][nm]["to_state"]
        c.add(lib.render_line(X0, y + 14, [(gln.fit(nm, LW - 20, 12.5), "m", "@" + gln.url(d.path, d.line))], 12.5,
                              "ink"))
        gln.bar(c, X0 + LW, y + 2, BW * s["all"] / top, 16, [(s["project"], "blue"), (s["library"], "grey")])
        c.text(X0 + LW + BW * s["all"] / top + 10, y + 14,
               f"{num(s['project'])} + {num(s['library'])} = {num(s['all'])}", 12.5, "ink")
        c.text(X0 + LW + BW + 330, y + 14, str(s["depth"]), 12.5, "ink", anchor="end")
        c.text(X0 + LW + BW + 560, y + 14, gating.stands_before(before[nm]), 12.5, "ink", anchor="end")
        y += 26
    y += 6
    y += c.legend(X0, y, [("box", "blue", "the project's"), ("box", "grey", "the library's")], size=12.5) + 30

    # ---- band 4
    y += c.heading(X0, y, "4. How to read these")
    third = (WW - 2 * G) / 3
    n_all = sum(len(r) for _, _, r in gates)
    n_found = sum(1 for _, _, rows in gates for _, b, _ in rows if b)
    lo = min(gates, key=lambda x: GA["gates"][x[0]]["to_state"]["project"])
    hi = max(gates, key=lambda x: GA["gates"][x[0]]["to_state"]["project"])
    notes = [
        ("One step", "grey", [
            "A statement **mentions** a declaration if the gate's type in the export refers to it. That is one "
            "step: the definitions quoted in band 1 are written in further names, which are not opened.",
            f"A declaration is quoted as its file has it at the pinned commit, at most {QUOTE_MAX} lines of it; a "
            "line too long for the card is cut and ends ` …`. Variables and notation in force are not part of the "
            "text.",
        ]),
        ("To state, not to prove", "amber", [
            "**To state** a gate counts what its type refers to and, from each of those, what is needed to state "
            "it and, unless it is a theorem, what its value refers to. A theorem met on the way counts by its "
            "statement alone. This is the poster's definition (`tools/lean-deps/gates.py`), not a notion of Lean.",
            f"By it, stating a gate takes between {num(GA['gates'][lo[0]]['to_state']['project'])} "
            f"(`{lo[0].split('.')[-1]}`) and {num(GA['gates'][hi[0]]['to_state']['project'])} "
            f"(`{hi[0].split('.')[-1]}`) declarations of the project. What a gate stands before (T2 to T31) "
            "counts proofs as well.",
        ]),
        ("Text and export", "green", [
            f"Which declarations a statement mentions is read from the export; where each is declared, from the "
            f"files. Of the {n_all} mentions drawn, {n_found} are found in the file the name rule gives, under "
            "their own name; the others are not (among them fields, constructors, instances and generated "
            "proofs: this sorting is the poster's reading of their names).",
            f"**For each of the {len(opened)} gates of band 1 the text of the statement names every declaration "
            "the export says it mentions.** The build fails if that stops. In band 2 a statement also mentions "
            "declarations its text does not name.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, b, acc, draw=False, size=13.5) for tt, acc, b in notes)
    for i, (tt, acc, b) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, b, acc, h=h, size=13.5)
    return c
