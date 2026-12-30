"""T1 — Which theorem uses which: what lies under each theorem of `Results`, read from the solution export.

`tools/lean-deps` reads the export of the solution that Andrew Sutherland's page publishes (99.7 GB of terms):
for every declaration, the constants its statement and its proof mention. This poster draws, for each of the
theorems of `Results`, how many declarations lie under it, how much of that lies under each other theorem, which
theorems are reached from which, and the project's theorems that several proofs cite directly. The build fails if
a closure, a reach, a shared citation, the axioms, the counts or the common body differ from what is recorded
here, or if the export's reach differs from what R1 reads in the sources."""
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "T1", "uses"

W = 3000
G = 32
# The export, as tools/lean-deps counted it. `records` is the page's count of declarations.
COUNTS = {"records": 2314919, "declarations": 2375809, "project": 2127401, "library": 248408,
          "references": 247990667, "lines": 1714615667}
AXIOMS = ["Classical.choice", "Quot.sound", "propext"]      # under every one of the theorems, and no other
# Under each theorem: the project's declarations, the library's, and the project's that lie under no other
# theorem (None for a theorem that restates others).
CLOSURE = {
    "words": (1556612, 237427, 61),
    "cusp_forms_are_covers": (1532959, 236812, 57),
    "ramanujan_selberg": (1558811, 237502, 6),
    "riemann_hypothesis_standard_and_pairs": (1554638, 237498, 1),
    "base_change_induction_strong_artin": (1554638, 237498, 1),
    "purity_and_riemann_hypothesis": (1541371, 237221, 0),
    "eigenvalue_one_quarter_implies_artin": (1559500, 237544, 592),
    "cusp_forms_equiv_irreducible_representations": (1543714, 237303, 182),
    "functoriality_all_representations": (1545762, 237307, 1669),
    "galois_to_automorphic": (1544074, 237273, 1),
    "riemann_hypothesis_automorphic_and_sato_tate": (1544812, 237313, 177),
    "automorphic_to_galois": (1552718, 237386, 6152),
    "arithmetic_representations_de_rham": (1555594, 237478, 1),
    "weight_monodromy_theorem": (1555388, 237471, 1),
    "artin_type_implies_artin": (1554233, 237470, 312),
    "weights_zero_one_iff_abelian_varieties": (1635225, 238747, 502),
    "hasse_weil_smooth_proper": (1556984, 237519, 5861),
    "section_conjecture_theorem": (2000118, 244396, 362760),
    "p_curvature_theorem": (73437, 145025, 12920),
    "ramanujan": (1558812, 237502, None),
    "riemannForMotives": (1563433, 237608, None),
    "automorphyOfMotives": (1561582, 237591, None),
    "grandRiemann": (1558222, 237587, None),
    "eigenvalueOneQuarter": (1559854, 237553, None),
    "points_are_zeros_definition": (55926, 110757, 22949),
    "shtukas_definition": (98366, 128253, 62),
    "periodRings": (5936, 62787, 1),
    "arthurForm": (60020, 140981, 1933),
    "genericTempered": (60500, 140318, 2413),
}
# The theorems of Results that lie under another: the export's reading, and the sources' (R1's arrows).
REACHES = {
    "arithmetic_representations_de_rham": ["purity_and_riemann_hypothesis"],
    "ramanujan": ["ramanujan_selberg"],
    "riemannForMotives": ["purity_and_riemann_hypothesis", "galois_to_automorphic", "hasse_weil_smooth_proper"],
    "automorphyOfMotives": ["galois_to_automorphic", "hasse_weil_smooth_proper"],
    "grandRiemann": ["riemann_hypothesis_standard_and_pairs", "riemann_hypothesis_automorphic_and_sato_tate"],
    "eigenvalueOneQuarter": ["eigenvalue_one_quarter_implies_artin", "artin_type_implies_artin"],
}
# The project's theorems that the proofs of two or more theorems (those that restate no other) mention directly.
SHARED = {
    "Collection.Top.transfers": ["cusp_forms_are_covers", "cusp_forms_equiv_irreducible_representations"],
    "GeneralLinearForms.MainTheorems₃.Parametric.covers": ["cusp_forms_are_covers",
                                                           "cusp_forms_equiv_irreducible_representations"],
    "MainClauses.ArithmeticGeometry.Congruence.result": ["ramanujan_selberg", "eigenvalue_one_quarter_implies_artin"],
    "MainClauses.ArithmeticGeometry.DescentOverNumberFields.result": [
        "base_change_induction_strong_artin", "arithmetic_representations_de_rham", "weight_monodromy_theorem",
        "artin_type_implies_artin"],
    "MainClauses.ArithmeticGeometry.Field.result": [
        "words", "purity_and_riemann_hypothesis", "galois_to_automorphic",
        "riemann_hypothesis_automorphic_and_sato_tate", "hasse_weil_smooth_proper"],
    "MainClauses.ArithmeticGeometry.Place.result": ["words", "galois_to_automorphic", "automorphic_to_galois"],
    "MainClauses.ArithmeticGeometry.WeightMonodromyEveryPrime.IsWeilDeligneAt._proof_1": [
        "arithmetic_representations_de_rham", "weight_monodromy_theorem"],
    "MainClauses.ArithmeticGeometry.WeightMonodromyEveryPrime.result": ["arithmetic_representations_de_rham",
                                                                        "weight_monodromy_theorem"],
    "MainClauses.ArithmeticGeometry.descents": ["base_change_induction_strong_artin",
                                                "functoriality_all_representations"],
    "MainClauses.ArithmeticGeometry.grand_riemann_hypothesis_holds": [
        "riemann_hypothesis_standard_and_pairs", "riemann_hypothesis_automorphic_and_sato_tate"],
    "MainClauses.ArithmeticGeometry.models": ["words", "ramanujan_selberg", "riemann_hypothesis_standard_and_pairs",
                                              "base_change_induction_strong_artin"],
    "SectionsAndComplements.Close.Gr.result": ["functoriality_all_representations",
                                               "riemann_hypothesis_automorphic_and_sato_tate"],
    "SectionsAndComplements.Close.Gu.result": ["riemann_hypothesis_standard_and_pairs",
                                               "base_change_induction_strong_artin"],
    "SectionsAndComplements.Close.WeilForm.result": ["functoriality_all_representations",
                                                     "riemann_hypothesis_automorphic_and_sato_tate"],
}
# The common body: this many of the project's declarations lie under exactly `theorems` of the 24 theorems that
# restate no other, the largest such group; `least_shared` is the least share (in %, rounded down) that two of
# those theorems have in common, of the smaller of the two.
CORE = {"theorems": 18, "declarations": 1410345, "least_shared": 98}
SMALL = ["p_curvature_theorem", "points_are_zeros_definition", "shtukas_definition", "periodRings", "arthurForm",
         "genericTempered"]             # the theorems outside it: under each, fewer than a million of the project's
N_UNREACHED = 24419                     # the project's declarations in the export under none of the theorems


def read(g, u):
    ts = u["theorems"]
    pr = {t["name"]: t["closure"]["project"] for t in ts}
    base = u["base"]
    big = [n for n in base if pr[n] > 1_000_000]
    hist = u["union"]["by_number_of_base_closures"]
    k = max(range(2, len(hist)), key=lambda i: hist[i])
    sh = u["shared"]
    least = min(100 * sh[a][b] // min(pr[a], pr[b]) for a in big for b in big if a != b)
    return pr, big, {"theorems": k, "declarations": hist[k], "least_shared": least}


def check(g, u, pr, big, core):
    d, ex = u["declarations"], u["export"]["counts"]
    counts = {"records": ex["records"], "declarations": d["all"], "project": d["project"], "library": d["library"],
              "references": d["references"], "lines": ex["lines"]}
    if counts != COUNTS:
        raise ValueError(f"T1: the export gives {counts}, COUNTS says {COUNTS}")
    closure = {t["name"]: (t["closure"]["project"], t["closure"]["library"], t["own"]) for t in u["theorems"]}
    if closure != CLOSURE:
        diff = sorted(k for k in set(closure) | set(CLOSURE) if closure.get(k) != CLOSURE.get(k))
        raise ValueError(f"T1: what lies under {diff} is {[closure.get(k) for k in diff]}, CLOSURE says "
                         f"{[CLOSURE.get(k) for k in diff]}")
    reaches = {t["name"]: t["reaches"] for t in u["theorems"] if t["reaches"]}
    if reaches != REACHES:
        raise ValueError(f"T1: the export's reach among the theorems is {reaches}, REACHES says {REACHES}")
    cites = {t.name: sorted(t.cites) for t in g.theorems if t.cites}
    if {k: sorted(v) for k, v in reaches.items()} != cites:
        raise ValueError(f"T1: the export's reach among the theorems is {reaches}, the sources cite {cites} (R1): "
                         "the two readings no longer agree; re-read the card on reach")
    for t in u["theorems"]:
        direct = sorted(n[len(gln.NS) + 1:] for n in t["proof_refs"]["project"] if n.startswith(gln.NS + "."))
        if direct != sorted(t["reaches"]) or any(n.startswith(gln.NS + ".") for n in t["statement_refs"]["project"]):
            raise ValueError(f"T1: {t['name']} reaches {t['reaches']} and its proof mentions {direct} directly; the "
                             "poster says every theorem reached is mentioned by the proof itself, and by no statement")
    if u["cited_by_several"] != SHARED:
        raise ValueError(f"T1: the theorems several proofs cite are {u['cited_by_several']}, SHARED says {SHARED}")
    under = sorted({a for t in u["theorems"] for a in t["axioms"]})
    if under != AXIOMS or u["axioms"] != AXIOMS or any(t["axioms"] != AXIOMS for t in u["theorems"]):
        raise ValueError(f"T1: the export's axioms are {u['axioms']}, under the theorems {under}; AXIOMS says "
                         f"{AXIOMS} under every one")
    if sorted(g.comparator["permitted_axioms"]) != AXIOMS:
        raise ValueError(f"T1: comparator.json permits {g.comparator['permitted_axioms']}, AXIOMS says {AXIOMS}")
    small = [n for n in u["base"] if n not in big]
    if core != CORE or small != SMALL or len(big) != CORE["theorems"]:
        raise ValueError(f"T1: the common body is {core}, outside it {small}; CORE and SMALL say {CORE}, {SMALL}: "
                         "re-read the card on the common body")
    if min(pr[n] for n in big) <= 1_500_000 or max(pr[n] for n in small) >= 100_000:
        raise ValueError("T1: a theorem of the common body has no more than 1,500,000 of the project's declarations "
                         "under it, or one outside it has 100,000 or more; re-read the card on the common body")
    if d["project"] - u["union"]["project"] != N_UNREACHED:
        raise ValueError(f"T1: {d['project'] - u['union']['project']} of the project's declarations are under none "
                         f"of the theorems, N_UNREACHED says {N_UNREACHED}")
    if d["by_kind"]["axiom"] != len(AXIOMS) or d["project_by_kind"]["axiom"]:
        raise ValueError("T1: the project now declares an axiom; re-read the card on axioms")


def build():
    g = gln.load()
    u = gln.load_uses(g)
    pr, big, core = read(g, u)
    check(g, u, pr, big, core)
    ts = u["theorems"]
    d, ex = u["declarations"], u["export"]
    names = [t["name"] for t in ts]
    sh = u["shared"]
    c = Canvas(ID, f"Which theorem uses which: what lies under each of the {len(ts)} theorems of `Results`",
               f"Read from the solution export of [[@{g.page['url']}|Andrew Sutherland's page]]: "
               f"{num(COUNTS['lines'])} lines holding {num(d['all'])} declarations and the terms of their statements "
               "and proofs. A declaration **refers** to each constant its statement or its proof mentions; what "
               "**lies under** a theorem is everything reached from it by references. **Rows**: each theorem, with "
               "how many declarations lie under it. **Matrix**: how much of what lies under the row's theorem also "
               "lies under the column's. **Below**: the theorems reached from others, and the project's theorems "
               "that several proofs cite. **This reads which constants the terms mention; it is not a kernel and "
               "checks no proof.** " + gln.NOT_BUILT,
               W, f"`diagrams/src/lean-uses.json`, written by `tools/lean-deps` from the export (sha256 "
               f"`{ex['sha256']['compressed'][:16]}…` compressed, `{ex['sha256']['uncompressed'][:16]}…` unpacked, "
               f"both as the page states) of `{gln.REPO}` at {gln.short(ex['library_commit'])}; the names the "
               f"sources declare, {gln.LEXICAL}, at {gln.short(u['declared_at'])}.",
               state=f"State drawn: the export of {gln.REPO} at {gln.short(ex['library_commit'])}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: rows and matrix
    y += c.heading(X0, y, "1. Under each theorem, and how much of it is under each other theorem")
    NW, BW, TW = 392, 300, 316
    MX = X0 + NW + BW + TW + 24
    cell = (c.x1 - MX) / len(names)
    head_h, row = 232, 30
    my = y + head_h
    top = max(t["closure"]["all"] for t in ts)
    c.text(X0 + NW, my - 12, "declarations under it", 12, "faint")
    c.text(X0 + NW + BW + 14, my - 12, "the project's · the library's · its own", 12, "faint")
    for j, b in enumerate(names):
        cx = MX + j * cell + cell / 2
        c.add(f'<text transform="translate({cx + 4:.1f} {my - 10:.1f}) rotate(-58)" font-family="{lib.MONO}" '
              f'font-size="11.5" {lib.fill("muted")}>{gln.fit(b, 262, 11.5)}</text>')
    for i, t in enumerate(ts):
        a = t["name"]
        yy = my + i * row
        c.text(X0, yy + 20, f"`{a}`", 13)
        cl = t["closure"]
        own = t["own"] or 0
        gln.bar(c, X0 + NW, yy + 7, BW * cl["all"] / top, 16,
                [(cl["project"] - own, "blue"), (own, "green"), (cl["library"], "grey")])
        c.text(X0 + NW + BW + 14, yy + 20, f"{num(cl['project'])} · {num(cl['library'])} · "
               + (num(t["own"]) if t["own"] is not None else "restates"), 12.5, "muted")
        for j, b in enumerate(names):
            x = MX + j * cell
            if a == b:
                c.add(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cell:.1f}" height="{row}" {lib.fs("panel", "line")} '
                      f'stroke-width="1"/>', yy + row)
                continue
            pc = 100 * sh[a][b] // pr[a]
            reach = b in t["reaches"]
            if reach:
                tok, ink = "green-t", "green"
            elif pc >= 90:
                tok, ink = "blue-t", "blue"
            elif pc >= 50:
                tok, ink = "amber-t", "amber"
            else:
                tok, ink = "bg", "faint"
            c.add(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cell:.1f}" height="{row}" {lib.fs(tok, "line")} '
                  f'stroke-width="1"/>', yy + row)
            c.add(lib.render_line(x + cell / 2, yy + 20, [(str(pc), "b" if reach else "r", None)], 12, ink,
                                  anchor="middle"))
    c.blocks.append((MX, y, c.x1, my + len(ts) * row, "matrix shared"))
    y = my + len(ts) * row + 16
    half = (WW - G) / 2
    c.legend(X0, y, [("box", "blue", "the project's declarations under it that lie under another theorem too"),
                     ("box", "green", "its own: under no other theorem that restates none"),
                     ("box", "grey", "the library's: Lean, Mathlib and what Mathlib depends on")],
             title="Bars, to one scale", maxw=half)
    y += c.legend(X0 + half + G, y, [
        ("box", "green", "the column's theorem itself lies under the row's"),
        ("box", "blue", "90% or more of the project's declarations under the row's theorem lie under the column's"),
        ("box", "amber", "50% to 89%"), ("box", "grey", "less than 50%")],
        title="Cells: the share, in % rounded down", maxw=half) + 26

    # ---- band 2: reach, and what several proofs cite
    LW = 1180
    RW = WW - LW - G
    y2 = y
    hl = c.heading(X0, y2, f"2. The theorems reached from another: {sum(len(v) for v in REACHES.values())} references")
    rows = []
    for t in ts:
        if t["reaches"]:
            kind = "restates them" if next(x for x in g.theorems if x.name == t["name"]).composite else "cites it"
            rows.append({"cells": [f"`{t['name']}`", " ".join(f"`{n}`" for n in t["reaches"]), kind],
                         "accent": "green"})
    th = c.table(X0, y2 + hl, [("Theorem", 370), ("Its proof mentions", 630), ("In the sources", 180)], rows, size=13)
    yl = y2 + hl + th + 18
    yl += c.card(X0, yl, LW, "Two readings, one answer", [
        "The middle column is read from the export: the theorems of `Results` that the proof's term mentions. The "
        "last is R1's reading of the Lean sources as text: a statement built from other statements with "
        "`type_of%`, or a proof that names another theorem.",
        "**They agree on every theorem**, and the build fails if they stop agreeing. No statement mentions a "
        "theorem of `Results`; every theorem reached is mentioned by the proof itself, not only through others.",
        f"The other {len(ts) - len(REACHES)} theorems reach no theorem of `Results`: what they share, they share "
        "below, in the project's own lemmas.",
    ], accent="green", size=13.5)

    XR = X0 + LW + G
    hr = c.heading(XR, y2, f"3. The project's theorems that two or more proofs cite directly: {len(SHARED)}")
    rows = [{"cells": [gln.fit(k, 620, 12.5), " ".join(f"`{n}`" for n in v)]} for k, v in SHARED.items()]
    th = c.table(XR, y2 + hr, [("Cited theorem", 650, {"mono": True}), ("By the proof of", RW - 650)], rows, size=12.5)
    yr = y2 + hr + th + 12
    yr += c.para(XR, yr + 14, RW, "Counted among the 24 theorems that restate no other. A proof cites a theorem "
                 "directly when its term mentions it; a name ending `_proof_1` is a proof Lean set apart from a "
                 "definition, not a lemma someone named.", 12.5, "muted") + 14
    y = max(yl, yr) + 26

    # ---- band 3: what it adds up to
    y += c.heading(X0, y, "4. What it adds up to")
    q = (WW - 3 * G) / 4
    biggest = sorted((t for t in ts if t["own"]), key=lambda t: -t["own"])[:4]
    cards = [
        (f"One body under {CORE['theorems']} theorems", "amber", [
            f"**{num(CORE['declarations'])}** of the project's declarations lie under exactly {CORE['theorems']} of "
            "the 24 theorems that restate no other, and under each of those lie more than a million and a half. "
            f"Any two of the {CORE['theorems']} have at least {CORE['least_shared']}% of the smaller in common.",
            f"The other {len(SMALL)} stand apart: " + ", ".join(f"`{n}`" for n in SMALL)
            + f", each with fewer than {num(100_000)} of the project's declarations under it.",
            f"That the {CORE['theorems']} rest on **one common body of the project** is this poster's reading of "
            "those counts. It does not say the theorems are one theorem, or that any part of that body is needed: "
            "a term can mention what it does not use.",
        ]),
        ("What is a theorem's own", "green", [
            "A declaration is a theorem's own when it lies under that theorem and under no other of the 24.",
            *[f"`{t['name']}`: {num(t['own'])}" for t in biggest],
            f"For {sum(1 for t in ts if t['own'] is not None and t['own'] <= 1)} theorems it is the theorem itself "
            "or nothing: everything under them is under another theorem too.",
        ]),
        ("Axioms", "blue", [
            f"The export declares {len(AXIOMS)} axioms: " + ", ".join(f"`{a}`" for a in AXIOMS) + ". All "
            f"{len(AXIOMS)} lie under every one of the {len(ts)} theorems, and they are the ones `comparator.json` "
            "permits.",
            "None is the project's. This is a count of the declarations the export marks as axioms, not a check "
            "that no proof was admitted some other way: that is what the kernels of F1 are for.",
        ]),
        ("The export, and the rule for whose a declaration is", "grey", [
            f"{num(COUNTS['records'])} declaration records, the count the page gives; {num(d['all'])} declarations "
            "once each inductive type, constructor and recursor is counted; "
            f"{num(d['references'])} references. Both checksums and the line count are the page's.",
            f"**The project's**: {num(d['project'])}. A declaration whose name, or a prefix of it, the sources "
            "declare; or private to a project module; or referring to one of those. **The library's**: "
            f"{num(d['library'])}, every other. The rule is the poster's, by names read as text.",
            f"{num(N_UNREACHED)} of the project's declarations lie under none of the {len(ts)} theorems: the export "
            f"also holds the {num(u['comparator_names_in_export'] - len(ts))} auxiliary names of `comparator.json`.",
        ]),
    ]
    h = max(c.card(0, 0, q, tt, b, acc, draw=False, size=13.5) for tt, acc, b in cards)
    for i, (tt, acc, b) in enumerate(cards):
        c.card(X0 + i * (q + G), y, q, tt, b, acc, h=h, size=13.5)
    return c
