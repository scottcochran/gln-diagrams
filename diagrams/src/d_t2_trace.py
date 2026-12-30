"""T2 — One proof traced: a theorem of `Results` followed down through what lies under it.

`tools/lean-deps/trace.py` follows one theorem through the solution export: what its statement and proof mention,
how far below it each declaration is, which declarations are gates (everything below a gate is reached only
through it), and which files hold what lies under it. This poster draws the route from the theorem to its first
gate, the chain of gates below, the levels, the directories, and the first gate under every theorem of `Results`.
The build fails if the route, a gate, a count, a level, a directory or a first gate differs from what is recorded
here, or if what lies under a theorem differs from what T1 draws."""
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "T2", "trace"

W = 3000
G = 32
THEOREM = "ramanujan_selberg"
UNDER = {"all": 1796313, "library": 237502, "project": 1558811, "references": 184385576}
# The theorem's own references to the project's declarations and to the library's: (project, library).
DIRECT = {"statement": (12, 20), "proof": (30, 23)}
# A shortest chain of references from the theorem to the first gate.
ROUTE = [
    "Results.ramanujan_selberg",
    "MainClauses.ArithmeticGeometry.Eigen.result",
    "MainClauses.ArithmeticGeometry.Eigen.glue",
    "Collection.Top.transfers",
    "ReciprocityAllWeights.transfers",
    "ReciprocityAllWeights.exact",
    "ArtinAllFields.EF.heads"
]
# The chain of gates, each with how many declarations it gates.
CHAIN = [
    ("ArtinAllFields.EF.heads", 636193),
    ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386382),
    ("ArtinSoluble.L.middleAt", 46405),
    ("ArtinSoluble.L.Multivectors.exists_local", 9649),
    ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
    ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
    ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
    ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
    ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361),
]
# The largest gates whose nearest gate is the theorem itself.
GATES = [
    ("ArtinAllFields.EF.heads", 636193),
    ("RankTwoForms.geometry", 79217),
    ("FormsAsCovers.Summit.Main.pieces", 31820),
    ("MainClauses.ArithmeticGeometry.Congruence.result", 25541),
    ("RamanujanBound.Main.ramanujan", 21083),
    ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
    ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 11762),
    ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942),
]
LEVELS = {"deepest": 59, "widest": 14, "widest_count": 140602, "tree_depth": 37, "no_gate": 318184}
DIRECTORIES = {"AbcConjecture": 35, "AbelianVarieties": 387, "AlgebraicGeometry": 65746, "ArtinConjecture": 385342, "AutomorphicForms": 81092, "ForMathlib": 8468, "Functoriality": 278872, "GaussianModel": 487378, "Motives": 1195, "PadicHodgeTheory": 4029, "Reciprocity": 214492, "Results": 9115, "several": 143, "unplaced": 22517}
CITED = (5, 4)       # theorems the proof mentions; those with more than 90% of everything under them
MIDDLE = (9, 22, 78)  # between these distances lie this many % (rounded down) of the declarations
PLACED = (33741, 33598)     # private declarations the name rules place; in their own module
# The first gate under each theorem of Results: the gate, and the theorems it is the first gate of.
FIRST_GATE = {
    "ArtinAllFields.EF.heads": [
        "arithmetic_representations_de_rham",
        "artin_type_implies_artin",
        "automorphic_to_galois",
        "automorphyOfMotives",
        "base_change_induction_strong_artin",
        "cusp_forms_are_covers",
        "cusp_forms_equiv_irreducible_representations",
        "eigenvalueOneQuarter",
        "eigenvalue_one_quarter_implies_artin",
        "functoriality_all_representations",
        "galois_to_automorphic",
        "grandRiemann",
        "hasse_weil_smooth_proper",
        "purity_and_riemann_hypothesis",
        "ramanujan_selberg",
        "riemannForMotives",
        "riemann_hypothesis_automorphic_and_sato_tate",
        "riemann_hypothesis_standard_and_pairs",
        "section_conjecture_theorem",
        "weight_monodromy_theorem",
        "weights_zero_one_iff_abelian_varieties",
        "words"
    ],
    "ArthurParameters.ramanujan_conjecture_arthur_form": [
        "arthurForm"
    ],
    "ArthurParameters.generic_tempered_of_iwahori_fixed": [
        "genericTempered"
    ],
    "PCurvatureTheory.grothendieck": [
        "p_curvature_theorem"
    ],
    "MainClauses.ArithmeticGeometry.Ring.monodromy": [
        "periodRings"
    ],
    "GaussianFoundations.Points.main": [
        "points_are_zeros_definition"
    ],
    "Results.ramanujan_selberg": [
        "ramanujan"
    ],
    "AbelianMotives.shtukas": [
        "shtukas_definition"
    ]
}


def short_path(f, tail=2):
    """A file as its directory, an ellipsis and its last `tail` parts."""
    parts = f.split("/")
    return f if len(parts) <= tail + 1 else "/".join([parts[0], "…", *parts[-tail:]])


def where(card, tail=2):
    f = card.get("where")
    if not f or f in ("several", "unplaced"):
        return f or ""
    return gln.at(f, text=short_path(f, tail))


def read(tr):
    lv = [x["project"] + x["library"] for x in tr["levels"]]
    wide = max(range(len(lv)), key=lambda i: lv[i])
    levels = {"deepest": len(lv) - 1, "widest": wide, "widest_count": lv[wide],
              "tree_depth": tr["gates"]["tree_depth"], "no_gate": tr["gates"]["nearest_gate_is_the_theorem"]}
    first = {}
    for t, v in tr["first_gate"].items():
        first.setdefault(v["name"], []).append(t)
    return lv, levels, first


def check(g, u, tr, lv, levels, first):
    if tr["theorem"] != THEOREM or tr["under"] != UNDER:
        raise ValueError(f"T2: the trace is of {tr['theorem']} with {tr['under']} under it; THEOREM and UNDER say "
                         f"{THEOREM}, {UNDER}")
    t1 = {t["name"]: t["closure"] for t in u["theorems"]}
    if any(t1[t]["all"] != v["under"] for t, v in tr["first_gate"].items()) or set(t1) != set(tr["first_gate"]) \
            or (t1[THEOREM]["project"], t1[THEOREM]["library"]) != (UNDER["project"], UNDER["library"]):
        raise ValueError("T2: what lies under a theorem differs between lean-trace.json and lean-uses.json (T1): "
                         "rebuild both from one run of tools/lean-deps")
    d = tr["direct"]
    direct = {k: (len(d[k]["project"]), d[k]["library"]) for k in ("statement", "proof")}
    if direct != DIRECT:
        raise ValueError(f"T2: the theorem's own references are {direct}, DIRECT says {DIRECT}")
    if not {r["name"] for r in d["statement"]["project"]} <= {r["name"] for r in d["proof"]["project"]}:
        raise ValueError("T2: the statement mentions a declaration the proof does not; the first band marks the "
                         "statement's references among the proof's: redraw it")
    thms = [r for r in d["proof"]["project"] if r["kind"] == "thm"]
    cited = (len(thms), sum(1 for r in thms if 10 * r["under"] > 9 * UNDER["all"]))
    kinds = sorted({r["kind"] for r in d["proof"]["project"]})
    if cited != CITED or kinds != ["def", "inductive", "thm"] \
            or sum(1 for r in d["proof"]["project"] if r["kind"] == "inductive") != 1:
        raise ValueError(f"T2: the proof cites {cited} theorems (all, and those with nine tenths under them) and "
                         f"mentions the kinds {kinds}; CITED says {CITED}: re-read the note under the first table")
    middle = 100 * sum(lv[MIDDLE[0]:MIDDLE[1] + 1]) // sum(lv)
    if middle != MIDDLE[2]:
        raise ValueError(f"T2: {middle}% of the declarations lie {MIDDLE[0]} to {MIDDLE[1]} references down, "
                         f"MIDDLE says {MIDDLE[2]}")
    route = [r["name"] for r in tr["route"]]
    chain = [(c["name"], c["gates"]) for c in tr["gates"]["chain"]]
    if route != ROUTE or chain != CHAIN:
        raise ValueError(f"T2: the route is {route} and the chain {chain}; ROUTE and CHAIN say {ROUTE}, {CHAIN}")
    if route[0] != gln.NS + "." + THEOREM or route[-1] != chain[0][0] \
            or len(route) - 1 != tr["gates"]["chain"][0]["distance"]:
        raise ValueError("T2: the route does not run from the theorem to the first gate by a shortest way")
    if any(c["kind"] != "thm" or not c["project"] for c in tr["gates"]["chain"]) \
            or any(r["kind"] != "thm" for r in tr["route"]):
        raise ValueError("T2: a step of the route or the chain is not a theorem of the project; the poster says "
                         "every one is")
    gates = [(c["name"], c["gates"]) for c in tr["gates"]["largest"]]
    if gates != GATES or gates[0] != chain[0]:
        raise ValueError(f"T2: the largest gates under the theorem are {gates}, GATES says {GATES}")
    if levels != LEVELS or sum(lv) != UNDER["all"]:
        raise ValueError(f"T2: the levels give {levels} and {sum(lv)} declarations; LEVELS says {LEVELS}")
    dirs = tr["where"]["directories"]
    if dirs != DIRECTORIES or sum(dirs.values()) != UNDER["project"]:
        raise ValueError(f"T2: the directories are {dirs}, DIRECTORIES says {DIRECTORIES}")
    if set(dirs) - {"several", "unplaced"} - set(g.tree["areas"]):
        raise ValueError("T2: a declaration is placed in a directory the checkout does not have")
    pc = tr["placement_check"]
    if (pc["private_tested"], pc["in_their_module"]) != PLACED:
        raise ValueError(f"T2: the placement check gives {pc}, PLACED says {PLACED}")
    if first != FIRST_GATE:
        raise ValueError(f"T2: the first gates are {first}, FIRST_GATE says {FIRST_GATE}")
    big = [t["name"] for t in u["theorems"] if t["closure"]["project"] > 1_000_000]
    if sorted(first[chain[0][0]] + first.get(gln.NS + "." + THEOREM, [])) != sorted(big):
        raise ValueError("T2: the theorems whose first gate is this trace's (or the traced theorem itself) are no "
                         "longer the theorems T1 finds on the common body; re-read the card on the first gate")


def build():
    g = gln.load()
    u = gln.load_uses(g)
    tr = gln.load_trace(g)
    lv, levels, first = read(tr)
    check(g, u, tr, lv, levels, first)
    ex, un = tr["export"], tr["under"]
    chain, route = tr["gates"]["chain"], tr["route"]
    c = Canvas(ID, f"One proof traced: `{THEOREM}`, down through the {num(un['all'])} declarations under it",
               f"Read from the solution export of [[@{g.page['url']}|Andrew Sutherland's page]], as T1 is. A "
               "declaration **refers** to each constant its statement or proof mentions. A declaration is a "
               "**gate** for another when every chain of references from the theorem to the other passes through "
               "it. **Left**: what the theorem itself mentions. **Right**: a shortest route of references from the "
               "theorem to its largest gate, then the chain of gates below. **Below**: how far down the "
               "declarations are, where their files are, and the first gate under each theorem of `Results`. "
               "**This reads which constants the terms mention; it is not a kernel, checks no proof, and a term "
               "can mention what it does not need.** " + gln.NOT_BUILT,
               W, f"`diagrams/src/lean-trace.json`, written by `tools/lean-deps/trace.py` from the export (sha256 "
               f"`{ex['sha256']['compressed'][:16]}…` compressed, as the page states) of `{gln.REPO}` at "
               f"{gln.short(ex['library_commit'])}; the files that declare each name, {gln.LEXICAL}, at "
               f"{gln.short(tr['declared_at'])}.",
               state=f"State drawn: the export of {gln.REPO} at {gln.short(ex['library_commit'])}")
    X0, WW = c.x0, c.x1 - c.x0
    y0 = c.y
    LW = 1400
    XR, RW = X0 + LW + G, WW - LW - G

    # ---- band 1 left: the theorem's own references
    d = tr["direct"]
    y = y0 + c.heading(X0, y0, f"1. What the theorem itself mentions: {DIRECT['proof'][0]} of the project's "
                       f"declarations, {DIRECT['proof'][1]} of the library's")
    in_statement = {r["name"] for r in d["statement"]["project"]}
    rows = []
    for r in d["proof"]["project"]:
        kind = {"thm": "theorem", "def": "definition"}.get(r["kind"], r["kind"])
        rows.append({"cells": [gln.fit(r["name"], 560, 12.5), kind + (" · stated" if r["name"] in in_statement else ""),
                               where(r), num(r["under"])],
                     "accent": "blue" if r["kind"] == "thm" else "grey"})
    th = c.table(X0, y, [("Mentioned by the proof", 590, {"mono": True}), ("Kind", 170), ("Declared in", 470),
                         ("Under it", LW - 1230, {"align": "right"})], rows, size=12.5)
    yl = y + th + 12
    yl += c.para(X0, yl + 14, LW, f"**stated**: the statement mentions it too ({DIRECT['statement'][0]} of the "
                 f"project's, and {DIRECT['statement'][1]} of the library's). **Under it**: the declarations reached "
                 f"from it, of {num(un['all'])} under the theorem. Of the {CITED[0]} theorems the proof cites, {CITED[1]} "
                 "each have more than nine tenths of that under them; the other references are definitions and "
                 "one inductive type.", 12.5, "muted") + 20

    # ---- band 1 right: the route, then the chain of gates
    y = y0 + c.heading(XR, y0, f"2. The route to the largest gate ({len(route) - 1} references), and the "
                       f"{len(chain)} gates below")
    ch, gap, bw = 46, 22, 330

    def node(yy, name, sub, accent, frac=None, count=None):
        c.rect(XR, yy, RW, ch, accent)
        c.text(XR + 14, yy + 19, f"`{gln.fit(name, RW - bw - 60, 13)}`", 13, bold=True)
        c.text(XR + 14, yy + 37, sub, 12, "muted")
        if frac is not None:
            c.add(f'<rect x="{XR + RW - bw - 14:.1f}" y="{yy + 9:.1f}" width="{max(bw * frac, 1.5):.1f}" height="12" '
                  f'rx="2" {lib.fs("amber", "amber")} stroke-width="1"/>', yy + 21)
            c.text(XR + RW - 14, yy + 38, count, 12, "muted", anchor="end")

    yy = y
    for i, r in enumerate(route[:-1]):
        node(yy, r["name"], "the theorem · " + where(r) if i == 0 else "refers to the next · " + where(r),
             "green" if i == 0 else "grey")
        c.arrow([(XR + 60, yy + ch), (XR + 60, yy + ch + gap)], "grey", label="refers to", lsize=11,
                loff=(52, 0))
        yy += ch + gap
    for i, k in enumerate(chain):
        nxt = ", ".join(num(x) for x in k["next"])
        node(yy, k["name"], f"{k['distance']} references below the theorem · " + where(k), "amber",
             frac=k["gates"] / un["all"],
             count=f"gates {num(k['gates'])} · the next largest beside it: {nxt}")
        if i < len(chain) - 1:
            c.arrow([(XR + 60, yy + ch), (XR + 60, yy + ch + gap)], "amber", label="its largest gate", lsize=11,
                    loff=(68, 0))
        yy += ch + gap
    yr = yy - gap + 14
    yr += c.legend(XR, yr, [("box", "green", "the theorem"), ("box", "grey", "a step of the route: a reference"),
                            ("box", "amber", "a gate: all it gates is reached only through it; the bar is its "
                             "share of what lies under the theorem")], title="Boxes", maxw=RW) + 10
    y = max(yl, yr) + 20

    # ---- band 2: how far down
    y += c.heading(X0, y, f"3. How far down: the declarations by their distance from the theorem, 0 to "
                   f"{LEVELS['deepest']} references")
    CW, CH = 1700, 250
    top = max(lv)
    bwid = CW / len(lv)
    for i, x in enumerate(tr["levels"]):
        bx = X0 + i * bwid
        hp, hl = CH * x["project"] / top, CH * x["library"] / top
        c.add(f'<rect x="{bx + 2:.1f}" y="{y + CH - hp:.1f}" width="{bwid - 4:.1f}" height="{max(hp, 0.8):.1f}" '
              f'{lib.fs("blue-t", "blue")} stroke-width="1.2"/>', y + CH)
        if hl > 0.4:
            c.add(f'<rect x="{bx + 2:.1f}" y="{y + CH - hp - hl:.1f}" width="{bwid - 4:.1f}" height="{hl:.1f}" '
                  f'{lib.fs("grey-t", "grey")} stroke-width="1.2"/>', y + CH)
        if i % 5 == 0:
            c.text(bx + bwid / 2, y + CH + 18, str(i), 12, "muted", anchor="middle")
    c.line(X0, y + CH, X0 + CW, y + CH, "line")
    c.text(X0 + (LEVELS["widest"] + 6) * bwid, y + 14, f"widest at {LEVELS['widest']} references: "
           f"{num(LEVELS['widest_count'])} declarations", 12.5, "muted")
    c.blocks.append((X0, y, X0 + CW, y + CH + 24, "chart levels"))
    c.legend(X0, y + CH + 34, [("box", "blue", "the project's"), ("box", "grey", "the library's")],
             title="Declarations at that distance", maxw=CW)
    XC = X0 + CW + G
    hc = c.card(XC, y, WW - CW - G, "What the levels and the gates say", [
        f"The proof mentions {DIRECT['proof'][0] + DIRECT['proof'][1]} declarations. Following references, the "
        f"rest lie up to **{LEVELS['deepest']} references** below; {MIDDLE[2]}% are {MIDDLE[0]} to "
        f"{MIDDLE[1]} below.",
        f"**{num(LEVELS['no_gate'])}** declarations have no gate but the theorem: more than one way leads to each. "
        f"The largest gate, `{CHAIN[0][0]}`, stands before {num(CHAIN[0][1])}, "
        f"{100 * CHAIN[0][1] // un['all']}% of everything under the theorem; gates nest "
        f"{LEVELS['tree_depth']} deep.",
        "That a gate is where a part of the proof is concentrated is this poster's reading. A gate is a fact "
        "about which constants terms mention: it does not say the theorem needs what is behind it, and it is "
        "not a step of the mathematical argument.",
    ], accent="amber", size=13.5)
    y += max(CH + 70, hc) + 26

    # ---- band 3: where, the largest gates, the first gate under every theorem
    third = (WW - 2 * G) / 3
    ya = y
    ha = c.heading(X0, ya, "4. Where what lies under it is declared")
    dirs = sorted(((v, k) for k, v in DIRECTORIES.items()), key=lambda e: (-e[0], e[1]))
    topd = dirs[0][0]
    yy = ya + ha
    for v, k in dirs:
        label = {"several": "declared in several files", "unplaced": "no rule places it"}.get(k)
        c.text(X0, yy + 18, label or f"[[@{gln.TREE}{k}|`{k}`]]", 13, "ink" if not label else "muted")
        c.add(f'<rect x="{X0 + 230:.1f}" y="{yy + 5:.1f}" width="{max((third - 420) * v / topd, 1.5):.1f}" '
              f'height="16" rx="3" {lib.fs("blue-t" if not label else "grey-t", "blue" if not label else "grey")} '
              'stroke-width="1.4"/>', yy + 22)
        c.text(X0 + third, yy + 18, f"{num(v)} · {100 * v / un['project']:.1f}%", 12.5, "muted", anchor="end")
        yy += 28
    absent = sorted(set(g.tree["areas"]) - set(DIRECTORIES))
    yy += c.para(X0, yy + 14, third, f"The project's {num(un['project'])} declarations under the theorem, in "
                 f"{num(tr['where']['files'])} files. Nothing under it is in "
                 + ", ".join(f"`{a}`" for a in absent) + ". A declaration's file is found from its name: of "
                 f"{num(PLACED[0])} private declarations, whose names carry their module, the rule places "
                 f"{num(PLACED[1])} in that module.", 12.5, "muted") + 14
    y1 = yy

    X2 = X0 + third + G
    hb = c.heading(X2, ya, "5. The largest gates right under the theorem")
    rows = [{"cells": [gln.fit(k["name"], 410, 12), where(k, 1), num(k["gates"])],
             "accent": "amber" if i == 0 else None} for i, k in enumerate(tr["gates"]["largest"])]
    th = c.table(X2, ya + hb, [("Gate", 430, {"mono": True}), ("Declared in", third - 530),
                               ("Gates", 100, {"align": "right"})], rows, size=12)
    y2 = ya + hb + th + 12
    y2 += c.para(X2, y2 + 14, third, "Each has the theorem as its nearest gate: no other declaration stands "
                 "before it. The first is the head of the chain above.", 12.5, "muted") + 14

    X3 = X2 + third + G
    n_same = len(FIRST_GATE[CHAIN[0][0]])
    hd = c.heading(X3, ya, "6. The first gate under each theorem of `Results`")
    rows = []
    for gate, ts in sorted(FIRST_GATE.items(), key=lambda e: (-len(e[1]), e[0])):
        who = f"**{len(ts)} theorems**" if len(ts) > 3 else " ".join(f"`{t}`" for t in ts)
        rows.append({"cells": [gln.fit(gate, 470, 12), who], "accent": "amber" if gate == CHAIN[0][0] else None})
    th = c.table(X3, ya + hd, [("Largest gate right under it", 490, {"mono": True}), ("Under", third - 490)], rows,
                 size=12)
    y3 = ya + hd + th + 12
    y3 += c.para(X3, y3 + 14, third, f"The gate this trace meets first is the first gate under {n_same} of the "
                 f"{len(tr['first_gate'])} theorems, gating between "
                 f"{num(min(v['gates'] for v in tr['first_gate'].values() if v['name'] == CHAIN[0][0]))} and "
                 f"{num(max(v['gates'] for v in tr['first_gate'].values() if v['name'] == CHAIN[0][0]))} "
                 f"declarations under each. With `ramanujan`, which restates `{THEOREM}` and so has it as its "
                 "gate, these are the theorems T1 finds on one common body.", 12.5, "muted") + 14
    c.ymax = max(c.ymax, y1, y2, y3)
    return c
