"""T43 — The declarations with no line of their own: what makes each of them.

T35 lists, in grey, the declarations of the project needed to state a first gate that no file declares under their
own name; T36 to T42 quote none of them. Here each is put under what makes it, by rules read from its name and from
the text (`gln.py`): a field or constructor under the line of its structure that introduces it, a generated proof
or auxiliary under its declaration, an instance Lean named under the `instance` line whose type spells the name.
The build fails if a declaration changes its place, or an instance line moves."""
import re

import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T43", "made"

W = 3000
G = 32
KINDS = [
    ("field", "a field: a line of its structure or class introduces it"),
    ("constructor", "a constructor: a line of its inductive type introduces it, or it is the `mk` of a structure"),
    ("parent", "the way to a parent: `toX` of a structure or class whose first lines say `extends` and name `X`"),
    ("for the type", "under a structure, class or inductive type, with no line the rules find"),
    ("proof", "`_proof_n` under a declaration a file declares"),
    ("auxiliary", "any other name under a declaration that is not a type: `_aux_n`, `match_n`, `_f`"),
    ("instance", "an instance Lean named (`inst…`), with no declared owner"),
    ("of an instance", "a proof or auxiliary under such an instance"),
    ("no owner", "no rule applies"),
]

# For each first gate, how many of its declarations with no line of their own fall under each kind of KINDS.
COUNTS = {'ArtinAllFields.EF.heads': {'field': 21, 'constructor': 1, 'proof': 50, 'instance': 4},
 'ArthurParameters.ramanujan_conjecture_arthur_form': {'field': 9, 'proof': 24, 'instance': 2},
 'ArthurParameters.generic_tempered_of_iwahori_fixed': {'field': 8, 'proof': 18, 'instance': 2},
 'PCurvatureTheory.grothendieck': {'auxiliary': 2},
 'MainClauses.ArithmeticGeometry.Ring.monodromy': {'proof': 87,
                                                   'auxiliary': 15,
                                                   'instance': 12,
                                                   'of an instance': 124},
 'GaussianFoundations.Points.main': {'field': 22,
                                     'constructor': 4,
                                     'parent': 8,
                                     'proof': 38,
                                     'auxiliary': 1,
                                     'instance': 10,
                                     'of an instance': 23},
 'AbelianMotives.shtukas': {'field': 52,
                            'constructor': 9,
                            'parent': 7,
                            'for the type': 5,
                            'proof': 52,
                            'auxiliary': 2,
                            'instance': 13,
                            'of an instance': 18}}
# All of them; those put on a line of a file; the instances Lean named, and those whose line is found.
TOTALS = (643, 141, 41, 25)
# The first twelve characters of the sha256 of each gate's rows (name, kind, owner, file, line).
GATES = {'ArtinAllFields.EF.heads': '6968a993e193',
 'ArthurParameters.ramanujan_conjecture_arthur_form': '5fbf74a16c75',
 'ArthurParameters.generic_tempered_of_iwahori_fixed': '02d4b04e39e6',
 'PCurvatureTheory.grothendieck': '12269331dd93',
 'MainClauses.ArithmeticGeometry.Ring.monodromy': '5853bcf09106',
 'GaussianFoundations.Points.main': '1a6a98b81dcd',
 'AbelianMotives.shtukas': 'ddde38c0926d'}
# The `instance` line found for each instance Lean named: file, line.
DIRECT = {'ArthurParameters.Chevalley.instMeasurableSpaceSpace': ('GaussianModel/ArthurParameters/Statement.lean', 47),
 'ArthurParameters.Split.instMeasurableSpaceSpace': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                                     56),
 'GaussianFoundations.Class.instInfSet': ('GaussianModel/Foundations/Classes/GeneratedClasses.lean', 16),
 'GaussianFoundations.Class.instPartialOrder': ('GaussianModel/Foundations/Classes/GeneratedClasses.lean', 13),
 'GaussianFoundations.Class.instPreorder': ('GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean', 37),
 'GaussianFoundations.Flag.instFunLikeMap': ('GaussianModel/Foundations/Flag/Defs.lean', 79),
 'GaussianFoundations.Flag.instMetricSpaceSq': ('GaussianModel/Foundations/Motives/FlagGeometry/Defs.lean', 32),
 'GaussianFoundations.Galois.SubField.instInfSet': ('GaussianModel/Foundations/Galois/Field.lean', 69),
 'GaussianFoundations.Galois.SubField.instPartialOrder': ('GaussianModel/Foundations/Galois/Field.lean', 63),
 'GaussianFoundations.Lin.Sub.instBoundedOrder': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 127),
 'GaussianFoundations.Lin.Sub.instLattice': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 117),
 'GaussianFoundations.Lin.Sub.instPartialOrder': ('GaussianModel/Foundations/LinearAlgebra/Basic.lean', 90),
 'GaussianFoundations.Ranked.instRankLatticeSub': ('GaussianModel/Foundations/LinearAlgebra/Rank.lean', 33),
 'LocalCorrespondence.LF.instMeasurableSpaceK': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                 20),
 'LocalCorrespondence.instNumberFieldF': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                          12),
 'PadicHodge.instAlgebraAcrisBcris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                      30),
 'PadicHodge.instAlgebraAinfAcris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                     24),
 'PadicHodge.instAlgebraAinfAinfP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                     12),
 'PadicHodge.instCommRingAcris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                  22),
 'PadicHodge.instCommRingAinfP': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                  11),
 'PadicHodge.instCommRingBcris': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/CrystallineDeRhamRings.lean',
                                  29),
 'ShtukaTheory.AlgebraicPrime.instMeasureSpace': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                                  54),
 'ShtukaTheory.AlgebraicPrime.instSMulGalQ': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                              27),
 'ShtukaTheory.instBorelSpaceGalQ': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                     19),
 'ShtukaTheory.instMeasurableSpaceGalQ': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                          18)}

_INST = re.compile(r"inst[A-Z]")


def classify(r):
    """(kind, owner, path, line): what makes the declaration, and the line of a file it is put on, if any."""
    name, w = r["name"], r["where"]
    parts = name.split(".")
    placed = w not in ("several", "unplaced")
    owner = None
    if placed:
        for k in range(len(parts) - 1, 0, -1):
            if gln.declares(w, ".".join(parts[:k])):
                owner = ".".join(parts[:k])
                break
    ip = next((k for k, p in enumerate(parts) if _INST.match(p)), None)
    if ip is not None and (owner is None or len(owner.split(".")) <= ip):
        inst = ".".join(parts[:ip + 1])
        found = gln.find_instance(inst)
        at = found[0][:2] if len(found) == 1 else (None, None)
        return ("instance" if name == inst else "of an instance"), inst, at[0], at[1]
    if owner is None:
        return "no owner", None, None, None
    b = gln.read_block(w, owner)
    tail = parts[len(owner.split(".")):]
    if len(tail) == 1 and b.kind in ("structure", "class", "inductive"):
        k = gln.field_line(b.lines, tail[0])
        if k is not None:
            return ("constructor" if r["kind"] == "ctor" else "field"), owner, w, b.line + k
        if r["kind"] == "ctor" and tail[0] == "mk":
            return "constructor", owner, w, b.line
        head = " ".join(b.lines)
        if tail[0].startswith("to") and re.search(r"(?<![\w'])extends(?![\w'])", head) \
                and gating.word(tail[0][2:]).search(head.split("extends", 1)[1]):
            return "parent", owner, w, b.line
        return "for the type", owner, w, None
    if len(tail) >= 1 and b.kind in ("structure", "class", "inductive"):
        return "for the type", owner, w, None
    if re.fullmatch(r"_proof_\d+", tail[-1]):
        return "proof", owner, w, None
    return "auxiliary", owner, w, None


def read(g, A, GA):
    out = []
    for gate in GA["first_gates"]:
        rows = []
        for r in GA["gates"][gate]["tree"]:
            if r["where"] not in ("several", "unplaced") and gln.declares(r["where"], r["name"]):
                continue
            rows.append((r, *classify(r)))
        out.append((gate, rows))
    return out


def facts(bands):
    counts = {gate: {k: sum(1 for x in rows if x[1] == k) for k, _ in KINDS if any(x[1] == k for x in rows)}
              for gate, rows in bands}
    insts = {}
    for _, rows in bands:
        for r, kind, owner, path, line in rows:
            if kind in ("instance", "of an instance"):
                insts[owner] = (path, line)
    every = [x for _, rows in bands for x in rows]
    totals = (len(every), sum(1 for x in every if x[4] is not None and x[1] not in ("instance", "of an instance")),
              len(insts), sum(1 for v in insts.values() if v[1] is not None))
    digests = {gate: gating.digest([f"{r['name']} {kind} {owner} {path} {line}" for r, kind, owner, path, line in rows])
               for gate, rows in bands}
    return counts, totals, digests, {k: v for k, v in sorted(insts.items()) if v[1] is not None}


def check(GA, bands):
    counts, totals, digests, direct = facts(bands)
    for name, got, want in (("COUNTS", counts, COUNTS), ("TOTALS", totals, TOTALS), ("GATES", digests, GATES),
                            ("DIRECT", direct, DIRECT)):
        if got != want:
            diff = sorted(n for n in set(got) | set(want) if got.get(n) != want.get(n)) \
                if isinstance(got, dict) else None
            raise ValueError(f"T43: the sources give {[got.get(n) for n in diff] if diff else got}"
                             f"{' for ' + str(diff) if diff else ''}, {name} says "
                             f"{[want.get(n) for n in diff] if diff else want}: re-read the poster")
    for gate, rows in bands:
        s = GA["gates"][gate]["to_state"]["project"]
        if any(sum(1 for x in rows if x[1] == k) and k not in dict(KINDS) for k in {x[1] for x in rows}):
            raise ValueError(f"T43: a declaration under {gate} has a kind the poster does not draw")
        if len(rows) > s:
            raise ValueError(f"T43: more declarations without a line than declarations under {gate}")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    bands = read(g, A, GA)
    check(GA, bands)
    counts, totals, _, direct = facts(bands)
    IDS = tracing.ids(g)
    c = Canvas(ID, f"The declarations with no line of their own: what makes each of the {num(totals[0])}",
               "`T35` lists in grey the declarations of the project needed to state a first gate that no file "
               "declares under their own name. Lean makes them from declarations the files do have. Here each is "
               "put under what makes it, by rules that read its name and the text: **band 1** counts them by kind "
               "for each gate, **band 2** lists them under their owners, with a link to the line where a rule "
               "finds one. **The rules are this poster's reading of names and text, not Lean's account of how it "
               "made a declaration.** " + gln.NOT_BUILT,
               W, "Which declarations: `diagrams/src/lean-gates.json`, read from the export by "
               f"`tools/lean-deps/gates.py`. Owners, fields and instance lines: the files of `{gln.REPO}` at "
               f"{gln.short(g.commit)}, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: the count
    y += c.heading(X0, y, f"1. By kind and by gate: {num(totals[0])} declarations")
    KW, CW0 = 1180, 170
    c.text(X0, y + 4, "kind, and the rule", 12.5, "muted")
    for j, (gate, _) in enumerate(bands):
        c.add(lib.render_line(X0 + KW + (j + 1) * CW0 - 10, y + 4, [(gln.fit(gate.split(".")[-1], CW0 - 14, 11.5),
                                                                    "m", None)], 11.5, "muted", anchor="end"))
    c.text(X0 + KW + (len(bands) + 1) * CW0 - 10, y + 4, "all", 12.5, "muted", anchor="end")
    y += 24
    for kind, rule in KINDS:
        tot = sum(counts[gate].get(kind, 0) for gate, _ in bands)
        if not tot:
            continue
        c.text(X0, y + 4, f"**{kind}** · {rule}", 13, "ink")
        for j, (gate, _) in enumerate(bands):
            v = counts[gate].get(kind, 0)
            c.text(X0 + KW + (j + 1) * CW0 - 10, y + 4, num(v) if v else "·", 13, "ink" if v else "faint",
                   anchor="end")
        c.text(X0 + KW + (len(bands) + 1) * CW0 - 10, y + 4, num(tot), 13, "ink", anchor="end", bold=True)
        y += 24
    c.line(X0, y - 8, X0 + KW + (len(bands) + 1) * CW0, y - 8)
    c.text(X0, y + 8, "all", 13, "ink", bold=True)
    for j, (gate, rows) in enumerate(bands):
        c.text(X0 + KW + (j + 1) * CW0 - 10, y + 8, num(len(rows)), 13, "ink", anchor="end", bold=True)
    c.text(X0 + KW + (len(bands) + 1) * CW0 - 10, y + 8, num(totals[0]), 13, "ink", anchor="end", bold=True)
    y += 44

    # ---- band 2: under their owners
    cw = (WW - G) / 2
    OW = 560
    S = 12

    def items(x, yy, maxw, segs):
        """Segments on one line, cut with … where they do not fit."""
        line, used = [], 0.0
        for text, style, href in segs:
            wd = lib.width(text, S, style)
            if used + wd > maxw - 20:
                line.append((" …", "r", None))
                break
            line.append((text, style, href))
            used += wd
        c.add(lib.render_line(x, yy, line, S, "muted"))

    for b, (gate, rows) in enumerate(bands, 2):
        theorems = [t for t, tr in A["traces"].items()
                    if [x["name"] for x in tr["gates"]["chain"] if not x["name"].startswith(gln.NS + ".")][0] == gate]
        y += c.heading(X0, y, f"{b}. Under {gate}: {num(len(rows))}")
        y += 6
        c.text(X0, y, "The first gate under " + " ".join(f"`{IDS[t]}`" for t in theorems[:8])
               + (f" and {len(theorems) - 8} more" if len(theorems) > 8 else "")
               + ". Each owner once, by the step and name of the first thing it makes; a name in the code face links to "
               "the line that introduces it.", 13, "muted")
        y += 24
        owners = {}
        for r, kind, owner, path, line in rows:
            owners.setdefault(owner, []).append((r, kind, path, line))
        entries = list(owners.items())
        per = (len(entries) + 1) // 2
        for i, (owner, made) in enumerate(entries):
            col, row = divmod(i, per)
            x, ry = X0 + col * (cw + G), y + row * 20 + 12
            inst = made[0][1] in ("instance", "of an instance")
            if owner is None:
                c.text(x, ry, "no owner", S, "muted")
            elif inst:
                at = direct.get(owner)
                c.add(lib.render_line(x, ry, [(gln.fit(owner, OW - 16, S), "m",
                                               "@" + gln.url(*at) if at else None)], S, "ink" if at else "muted"))
            else:
                bl = gln.read_block(made[0][2], owner)
                c.add(lib.render_line(x, ry, [(gln.fit(owner, OW - 16, S), "m", "@" + gln.url(bl.path, bl.line))],
                                      S, "ink"))
            segs = []
            if inst:
                at = direct.get(owner)
                if at:
                    text = gln.source(at[0]).split("\n")[at[1] - 1].strip()
                    segs.append((gln.fit(text, 560, S), "m", "@" + gln.url(*at)))
                else:
                    segs.append(("no `instance` line spells this name", "r", None))
            for r, kind, path, line in made:
                if kind in ("field", "constructor", "parent", "for the type"):
                    segs.append(("  " if segs else "", "r", None))
                    segs.append((r["name"].split(".")[-1], "m", "@" + gln.url(path, line) if line else None))
            for kind, one, many in (("proof", "proof", "proofs"), ("auxiliary", "auxiliary", "auxiliaries"),
                                    ("of an instance", "under it", "under it"), ("no owner", "name", "names")):
                n = sum(1 for m in made if m[1] == kind)
                if n:
                    segs.append((("  ·  " if segs else "") + f"{n} {one if n == 1 else many}", "r", None))
            items(x + OW, ry, cw - OW, segs)
        y += per * 20 + 34

    # ---- how to read
    y += c.heading(X0, y, f"{len(bands) + 2}. How to read these")
    third = (WW - 2 * G) / 3
    n_kind = {k: sum(counts[gate].get(k, 0) for gate, _ in bands) for k, _ in KINDS}
    on_type = n_kind["field"] + n_kind["constructor"] + n_kind["parent"]
    notes = [
        ("On a line", "grey", [
            f"{num(on_type)} of the {num(totals[0])} are fields, constructors and ways to a parent that a line "
            "of a structure, class or inductive type introduces. Those lines are in the text `T36` to `T42` quote: "
            "the declaration has no line of its own, and it is quoted all the same.",
            f"{num(n_kind['for the type'])} more sit under such a type and no rule finds their line: recursors and "
            "the like, by their names.",
        ]),
        ("Made from a declaration", "amber", [
            f"{num(n_kind['proof'])} are named `_proof_n` under a declaration a file has and "
            f"{num(n_kind['auxiliary'])} are other auxiliaries. That Lean splits them off the owner's text as it "
            "elaborates is the poster's reading of the names; the poster does not say which part of the text "
            "each one is.",
            "Nothing here is quoted for them: the owner's text, where a first gate is stated in it, is in "
            "`T36` to `T42`.",
        ]),
        ("Instances Lean named", "green", [
            f"{num(n_kind['instance'] + n_kind['of an instance'])} are instances with no name in the text, or "
            f"proofs and auxiliaries under one: {totals[2]} instances in all. An instance is found when one "
            "`instance` line of the whole checkout, in the namespace the name gives, has a type that spells the "
            "name.",
            f"**{totals[3]} of the {totals[2]} are found, each on one line**; the others are written with "
            "notation or take in arguments the text leaves implicit, and the rule does not find them. The build "
            "fails if a found line moves.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
