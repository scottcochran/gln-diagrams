"""T56 — Reach: which theorems of `Results` reach three named declarations, and how.

T2 to T31 follow each theorem down to its largest gates. This poster asks the other way: of three declarations it
names, which theorems reach each, how far away it is, how much of what lies under a theorem uses it, whether any
one declaration stands on every way to it, and whether it is still reached with the other two taken out. The
three are the poster's choice: `GaussianFoundations.Main.riemann`, whose statement is the library's
`RiemannHypothesis`; `GaussianFoundations.Join.weilBound`, which its one-line proof cites; and
`GaussianFoundations.Seed.claim`, two gates below that. The build fails if a declaration's file, line or text
differs from TARGETS or QUOTED, if a reach, a distance, a count or a chain differs from what is recorded here, or
if one of the sentences of band 5 stops being true of the file."""
import hashlib

import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T56", "reach"

W = 3000
G = 32
SEED = "GaussianFoundations.Seed.claim"
BOUND = "GaussianFoundations.Join.weilBound"
RH = "GaussianFoundations.Main.riemann"
# Each of the three: its file, the line that declares it, the lines of the declaration, and the first twelve
# characters of the sha256 of its text.
TARGETS = {
    "GaussianFoundations.Seed.claim": ('GaussianModel/Foundations/PlanarCrossing/Main.lean', 17, 4, 'e8977ae450af'),
    "GaussianFoundations.Join.weilBound": ('GaussianModel/Foundations/Assembly/RiemannHypothesis.lean', 18, 1, 'a2d2f4e8cc83'),
    "GaussianFoundations.Main.riemann": ('GaussianModel/Foundations/RiemannHypothesisAndCodes.lean', 9, 1, '755589c9f910'),
}
# The declarations of the project it takes to state the seed that a file declares under their own name: the line,
# the lines, the digest. All are in one file, the seed's `Defs.lean`.
QUOTED = {
    "GaussianFoundations.Seed.IsSquare": (22, 5, '9466bedb0b54'),
    "GaussianFoundations.Seed.IsThin": (28, 5, '5b6f09cac060'),
    "GaussianFoundations.Seed.ofInt": (7, 1, '03b9ec8e5415'),
    "GaussianFoundations.Seed.crossing": (20, 1, 'fcd707b1397e'),
    "GaussianFoundations.Seed.Near": (11, 2, 'bc32d4ff3c46'),
    "GaussianFoundations.Seed.nearSpan": (14, 2, 'b731b294fbaa'),
    "GaussianFoundations.Seed.CrossingBuilt": (34, 4, '806c14b188aa'),
    "GaussianFoundations.Seed.Claim": (39, 1, '26d96a0505ee'),
}
# For each of the three: the declarations under it (all, the project's), the declarations of the export that use
# it, its direct users, and what it takes to state it (the project's, the library's).
USERS = {
    "GaussianFoundations.Seed.claim": (32816, 3011, 44037, 3, 10, 1875),
    "GaussianFoundations.Join.weilBound": (110748, 18221, 16270, 20, 32, 7346),
    "GaussianFoundations.Main.riemann": (111692, 18284, 5302, 45, 0, 4819),
}
# For each theorem: the least number of references to the seed, to the bound, to the theorem of the Riemann
# hypothesis; None where it is not reached.
REACH = {
    "words": (8, 8, 9),
    "cusp_forms_are_covers": (6, 7, 7),
    "ramanujan_selberg": (9, 9, 9),
    "riemann_hypothesis_standard_and_pairs": (4, 2, 1),
    "base_change_induction_strong_artin": (8, 9, 9),
    "purity_and_riemann_hypothesis": (7, 7, 8),
    "eigenvalue_one_quarter_implies_artin": (7, 7, 8),
    "cusp_forms_equiv_irreducible_representations": (7, 7, 7),
    "functoriality_all_representations": (8, 9, 9),
    "galois_to_automorphic": (10, 12, 11),
    "riemann_hypothesis_automorphic_and_sato_tate": (8, 8, 8),
    "automorphic_to_galois": (9, 9, 9),
    "arithmetic_representations_de_rham": (8, 8, 9),
    "weight_monodromy_theorem": (9, 11, 10),
    "artin_type_implies_artin": (8, 10, 9),
    "weights_zero_one_iff_abelian_varieties": (9, 10, 10),
    "hasse_weil_smooth_proper": (8, 10, 9),
    "section_conjecture_theorem": (9, 9, 10),
    "p_curvature_theorem": (7, 6, 13),
    "ramanujan": (10, 10, 10),
    "riemannForMotives": (8, 8, 9),
    "automorphyOfMotives": (9, 11, 10),
    "grandRiemann": (5, 3, 2),
    "eigenvalueOneQuarter": (8, 8, 9),
    "points_are_zeros_definition": (5, 6, None),
    "shtukas_definition": (5, 5, 5),
    "periodRings": (None, None, None),
    "arthurForm": (None, None, None),
    "genericTempered": (None, None, None),
}
# For each theorem: how many declarations under it use each of the three (0 where it is not reached).
USING = {
    "words": (41513, 14513, 3947),
    "cusp_forms_are_covers": (41469, 14469, 3903),
    "ramanujan_selberg": (41610, 14610, 4044),
    "riemann_hypothesis_standard_and_pairs": (41667, 14667, 4101),
    "base_change_induction_strong_artin": (41667, 14667, 4101),
    "purity_and_riemann_hypothesis": (41529, 14529, 3963),
    "eigenvalue_one_quarter_implies_artin": (41622, 14622, 4056),
    "cusp_forms_equiv_irreducible_representations": (41587, 14587, 4021),
    "functoriality_all_representations": (41847, 14847, 4281),
    "galois_to_automorphic": (41493, 14493, 3927),
    "riemann_hypothesis_automorphic_and_sato_tate": (41717, 14717, 4151),
    "automorphic_to_galois": (41758, 14758, 4192),
    "arithmetic_representations_de_rham": (41611, 14611, 4045),
    "weight_monodromy_theorem": (41566, 14566, 4000),
    "artin_type_implies_artin": (41566, 14566, 4000),
    "weights_zero_one_iff_abelian_varieties": (41777, 14768, 4166),
    "hasse_weil_smooth_proper": (41557, 14557, 3991),
    "section_conjecture_theorem": (41831, 14822, 4220),
    "p_curvature_theorem": (360, 193, 61),
    "ramanujan": (41611, 14611, 4045),
    "riemannForMotives": (41621, 14621, 4055),
    "automorphyOfMotives": (41572, 14572, 4006),
    "grandRiemann": (41840, 14840, 4274),
    "eigenvalueOneQuarter": (41626, 14626, 4060),
    "points_are_zeros_definition": (31, 24, 0),
    "shtukas_definition": (793, 500, 181),
    "periodRings": (0, 0, 0),
    "arthurForm": (0, 0, 0),
    "genericTempered": (0, 0, 0),
}
# For the theorems that reach the seed: the gates between the theorem and the seed, from the theorem down.
WAYS = {
    "words": [],
    "cusp_forms_are_covers": [],
    "ramanujan_selberg": [],
    "riemann_hypothesis_standard_and_pairs": [],
    "base_change_induction_strong_artin": [],
    "purity_and_riemann_hypothesis": [],
    "eigenvalue_one_quarter_implies_artin": [],
    "cusp_forms_equiv_irreducible_representations": [],
    "functoriality_all_representations": [],
    "galois_to_automorphic": [],
    "riemann_hypothesis_automorphic_and_sato_tate": [],
    "automorphic_to_galois": [],
    "arithmetic_representations_de_rham": [],
    "weight_monodromy_theorem": [],
    "artin_type_implies_artin": [],
    "weights_zero_one_iff_abelian_varieties": [],
    "hasse_weil_smooth_proper": [],
    "section_conjecture_theorem": [],
    "p_curvature_theorem": ['PCurvatureTheory.grothendieck', 'PCurvatureTheory.Units.grothendieck', 'PCurvatureTheory.Hull.theoremK'],
    "ramanujan": ['Results.ramanujan_selberg'],
    "riemannForMotives": [],
    "automorphyOfMotives": [],
    "grandRiemann": [],
    "eigenvalueOneQuarter": [],
    "points_are_zeros_definition": ['GaussianFoundations.Points.main'],
    "shtukas_definition": ['AbelianMotives.shtukas'],
}
# For the theorems that reach the seed: how many declarations under the theorem are reached through it alone.
ONLY = {
    "words": 326,
    "cusp_forms_are_covers": 326,
    "ramanujan_selberg": 326,
    "riemann_hypothesis_standard_and_pairs": 326,
    "base_change_induction_strong_artin": 326,
    "purity_and_riemann_hypothesis": 326,
    "eigenvalue_one_quarter_implies_artin": 326,
    "cusp_forms_equiv_irreducible_representations": 326,
    "functoriality_all_representations": 326,
    "galois_to_automorphic": 326,
    "riemann_hypothesis_automorphic_and_sato_tate": 326,
    "automorphic_to_galois": 326,
    "arithmetic_representations_de_rham": 326,
    "weight_monodromy_theorem": 326,
    "artin_type_implies_artin": 326,
    "weights_zero_one_iff_abelian_varieties": 326,
    "hasse_weil_smooth_proper": 326,
    "section_conjecture_theorem": 326,
    "p_curvature_theorem": 3710,
    "ramanujan": 326,
    "riemannForMotives": 326,
    "automorphyOfMotives": 326,
    "grandRiemann": 326,
    "eigenvalueOneQuarter": 326,
    "points_are_zeros_definition": 3806,
    "shtukas_definition": 3744,
}
# From `Main.riemann` to the seed.
FROM_RIEMANN = {'distance': 3,
 'chain': [('GaussianFoundations.Join.weilBound', 29120),
           ('GaussianFoundations.instFirstChargedBitModelsExist', 7737)],
 'using': 4,
 'only_through': 4199,
 'apart': False,
 'bound': 1}


def digest(lines):
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


def read(a):
    tg = {t["name"]: t for t in a["targets"]}
    blocks = {n: gln.read_block(t["where"], n) for n, t in tg.items()}
    own = [x for x in tg[SEED]["stated_in"]["project"] if gln.declares(x["where"], x["name"])]
    quoted = {x["name"]: gln.read_block(x["where"], x["name"]) for x in own}
    return tg, blocks, quoted


def check(g, u, a, tg, blocks, quoted):
    if list(tg) != [SEED, BOUND, RH]:
        raise ValueError(f"T56: lean-reach.json asks about {list(tg)}; the poster names {[SEED, BOUND, RH]}")
    got = {n: (b.path, b.line, len(b.lines), digest(b.lines)) for n, b in blocks.items()}
    if got != TARGETS:
        raise ValueError(f"T56: the three declarations are now {got}, TARGETS says {TARGETS}: re-read band 1")
    if any(b.kind != "theorem" for b in blocks.values()) or any(t["kind"] != "thm" for t in tg.values()):
        raise ValueError("T56: one of the three is no longer a theorem, in its file or in the export")
    gq = {n: (b.line, len(b.lines), digest(b.lines)) for n, b in quoted.items()}
    if gq != QUOTED or len({b.path for b in quoted.values()}) != 1:
        raise ValueError(f"T56: what the seed is stated in is now {gq}, in "
                         f"{sorted({b.path for b in quoted.values()})}; QUOTED says {QUOTED}, in one file")
    rest = [x["name"] for x in tg[SEED]["stated_in"]["project"] if x["name"] not in quoted]
    if any("._proof_" not in n for n in rest):
        raise ValueError(f"T56: {rest} are needed to state the seed and are neither declared by a file nor a "
                         "proof Lean set apart: re-read the panel of band 2")
    users = {n: (t["under"]["all"], t["under"]["project"], t["users"]["all"], len(t["direct"]),
                 len(t["stated_in"]["project"]), t["stated_in"]["library"]) for n, t in tg.items()}
    if users != USERS:
        raise ValueError(f"T56: the three count {users}, USERS says {USERS}")
    ths = [r for r in a["from"] if r["theorem"]]
    reach = {r["name"]: tuple(r["to"][n] and r["to"][n]["distance"] for n in (SEED, BOUND, RH)) for r in ths}
    using = {r["name"]: tuple(r["to"][n]["using"] if r["to"][n] else 0 for n in (SEED, BOUND, RH)) for r in ths}
    ways = {r["name"]: [c["name"] for c in r["to"][SEED]["chain"]] for r in ths if r["to"][SEED]}
    only = {r["name"]: r["to"][SEED]["only_through"] for r in ths if r["to"][SEED]}
    for label, now, rec in (("REACH", reach, REACH), ("USING", using, USING), ("WAYS", ways, WAYS),
                            ("ONLY", only, ONLY)):
        if now != rec:
            diff = sorted(k for k in set(now) | set(rec) if now.get(k) != rec.get(k))
            raise ValueError(f"T56: for {diff} the file gives {[now.get(k) for k in diff]}, {label} says "
                             f"{[rec.get(k) for k in diff]}: re-read bands 3 and 5")
    root = next(r for r in a["from"] if r["name"] == RH)
    s = root["to"][SEED]
    fr = {"distance": s["distance"], "chain": [(c["name"], c["gates"]) for c in s["chain"]], "using": s["using"],
          "only_through": s["only_through"], "apart": s["apart"], "bound": root["to"][BOUND]["distance"]}
    if fr != FROM_RIEMANN:
        raise ValueError(f"T56: from {RH} to the seed the file gives {fr}, FROM_RIEMANN says {FROM_RIEMANN}: "
                         "re-read band 2")
    if s["using"] != len(s["chain"]) + 2:
        raise ValueError(f"T56: {s['using']} declarations under {RH} use the seed, and band 2 draws "
                         f"{len(s['chain']) + 2}: re-read its card, which says they are the ones drawn")
    # --- the sentences of band 5
    for r in ths:
        t = r["to"]
        if (t[SEED] is None) != (t[BOUND] is None) or (t[RH] and not t[SEED]):
            raise ValueError(f"T56: {r['name']} reaches the seed and not the bound, or the reverse: the poster "
                             "says a theorem reaches both or neither; re-read band 5")
        if t[SEED] and (not t[SEED]["apart"] or t[SEED]["direct_users"] != len(tg[SEED]["direct"])):
            raise ValueError(f"T56: under {r['name']} the seed is not reached with the other two taken out, or "
                             "not all of its direct users lie under it: re-read the second card of band 5")
        if any(x and x["to_state"] for x in t.values()):
            raise ValueError(f"T56: one of the three is now needed to state {r['name']}: re-read the third card "
                             "of band 5, which says none is")
    if tg[RH]["stated_in"]["project"]:
        raise ValueError(f"T56: {RH} is now stated in declarations of the project: re-read its card, which says "
                         "its statement is the library's alone")
    if any(t["axioms"] != u["axioms"] for t in tg.values()):
        raise ValueError("T56: the axioms under one of the three are not the three T1 records")
    for r in a["from"]:
        if not r["theorem"] and r["under"] != tg[r["name"]]["under"]["all"]:
            raise ValueError(f"T56: lean-reach.json counts what lies under {r['name']} two ways")
    if any(t["users"]["all"] != t["users"]["project"] for t in tg.values()):
        raise ValueError("T56: a declaration of the library uses one of the three; the poster gives its users as "
                         "a share of the project's declarations")


def build():
    g = gln.load()
    u = gln.load_uses(g)
    a = gln.load_reach(g, u)
    tg, blocks, quoted = read(a)
    check(g, u, a, tg, blocks, quoted)
    IDS = tracing.ids(g)
    ths = [r for r in a["from"] if r["theorem"]]
    n_project = u["declarations"]["project"]
    reached = [r for r in ths if r["to"][SEED]]
    not_reached = [r["name"] for r in ths if not r["to"][SEED]]
    last = {SEED: "Seed.claim", BOUND: "Join.weilBound", RH: "Main.riemann"}
    c = Canvas(ID, f"Reach: which of the {len(ths)} theorems of `Results` reach `{last[SEED]}`, "
               f"`{last[BOUND]}` and `{last[RH]}`, and how",
               "T2 to T31 follow each theorem down to the declarations that stand before the most. This poster "
               "asks about three declarations it names: which theorems **reach** each (it lies under them, by "
               "T1's references), how many references away, how much of what lies under a theorem **uses** it, "
               "which **gates** stand on every way to it, and whether it is still reached with the other two "
               "taken out. **The three are this poster's choice, not a finding. That a proof's term reaches a "
               "declaration does not say the theorem needs it: a term can mention what it does not use, and "
               "another proof might avoid it.** " + gln.NOT_BUILT,
               W, "`diagrams/src/lean-reach.json`, written by `tools/lean-deps/reach.py` from the solution export "
               f"(the index T1 reads) of `{gln.REPO}` at {gln.short(a['export']['library_commit'])}; the text "
               f"quoted is from the files at {gln.short(g.commit)}, each declaration {gln.LEXICAL}.",
               state=f"State drawn: the export of {gln.REPO} at {gln.short(a['export']['library_commit'])}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S, LEAD = 12.5, 19

    def quote(x, yy, b, maxw):
        """The lines of a declaration, in the code face, each linked to its line of the file."""
        for k, ln in enumerate(b.lines):
            text = gln.fit(ln.replace("\t", "  "), maxw, S)
            lead = len(text) - len(text.lstrip(" "))
            c.add(lib.render_line(x + lib.width(" " * lead, S, "m"), yy + k * LEAD,
                                  [(text.lstrip(" "), "m", "@" + gln.url(b.path, b.line + k))], S, "ink"))
        return len(b.lines) * LEAD

    def panel(x, yy, w, n_lines):
        c.add(f'<rect x="{x:.1f}" y="{yy - 16:.1f}" width="{w:.1f}" height="{n_lines * LEAD + 8:.1f}" rx="4" '
              f'{lib.fs("bg", "line")} stroke-width="1"/>', yy + n_lines * LEAD)

    # ---- band 1: the three
    y += c.heading(X0, y, "1. The three declarations, as their files state them")
    third = (WW - 2 * G) / 3
    accents = {RH: "blue", BOUND: "amber", SEED: "green"}
    notes = {
        RH: [f"Its statement names no declaration of the project: it takes {num(tg[RH]['stated_in']['library'])} "
             "declarations of the library to state it and none other. `_root_.RiemannHypothesis` is the "
             "library's name.",
             f"Its proof is one line and cites `{last[BOUND]}`."],
        BOUND: [f"It takes {num(len(tg[BOUND]['stated_in']['project']))} declarations of the project to state it, and "
                f"{num(tg[BOUND]['stated_in']['library'])} of the library.",
                "It is stated for every number field `K`; the theorem beside it uses it at `ℚ`."],
        SEED: [f"It takes {num(len(tg[SEED]['stated_in']['project']))} declarations of the project to state it, all "
               f"in one file, and {num(tg[SEED]['stated_in']['library'])} of the library. Band 2 quotes them.",
               "Its statement is one name, `Claim`."],
    }
    hs = []
    for draw in (False, True):
        for k, n in enumerate((RH, BOUND, SEED)):
            t, b = tg[n], blocks[n]
            x = X0 + k * (third + G)
            body = [f"**Under it**: {num(t['under']['all'])} declarations, {num(t['under']['project'])} of them "
                    "the project's.",
                    f"**Used by** {num(t['users']['all'])} declarations of the export, "
                    f"{100 * t['users']['all'] / n_project:.1f}% of the project's {num(n_project)}; "
                    f"{len(t['direct'])} refer to it directly.", *notes[n]]
            bh = sum(c.para(0, 0, third - 32, "• " + s, 13.5, draw=False) + 4 for s in body)
            h = 16 + 22 + 22 + 4 * LEAD + 18 + bh + 10
            if not draw:
                hs.append(h)
                continue
            h = max(hs)
            gln.anchored(c, n, x, y, third, h, accents[n])
            c.rect(x, y, third, h, accents[n])
            c.add(lib.render_line(x + 16, y + 28, [(gln.fit(n, third - 32, 15), "mb", None)], 15, accents[n]))
            c.text(x + 16, y + 50, "theorem · " + gln.at(b.path, b.line, text=gln.fit(f"{b.path}:{b.line}",
                                                                                      third - 120, 12.5)),
                   12.5, "muted")
            ty = y + 76
            panel(x + 16, ty, third - 32, 4)
            quote(x + 28, ty, b, third - 56)
            by = ty + 4 * LEAD + 2
            for s in body:
                by += c.para(x + 16, by, third - 32, "• " + s, 13.5) + 4
            c.add("</g>")
    y += max(hs) + 30

    # ---- band 2: from the theorem of the Riemann hypothesis down to the seed, and what the seed is stated in
    LW = 1180
    RW = WW - LW - G
    y2 = y
    root = next(r for r in a["from"] if r["name"] == RH)
    s = root["to"][SEED]
    yl = y2 + c.heading(X0, y2, f"2. From `{last[RH]}` down to `{last[SEED]}`: one way")
    steps = [(RH, f"{num(root['under'])} declarations under it", "blue")]
    steps += [(cn["name"], f"stands before {num(cn['gates'])} of them", "amber") for cn in s["chain"]]
    steps += [(SEED, f"{num(s['only_through'])} of them are reached through it and no other way", "green")]
    for k, (nm, what, acc) in enumerate(steps):
        c.rect(X0, yl, LW, 54, acc)
        c.add(lib.render_line(X0 + 16, yl + 23, [(gln.fit(nm, LW - 32, 14), "mb", None)], 14, acc))
        c.text(X0 + 16, yl + 43, what, 12.5, "muted")
        yl += 54
        if k < len(steps) - 1:
            c.arrow([(X0 + 80, yl), (X0 + 80, yl + 24)], "amber", label="every way passes here", lsize=11,
                    loff=(84, 0))
            yl += 24
    yl += 16
    yl += c.card(X0, yl, LW, "What the chain says", [
        f"`{last[RH]}` is {s['distance']} references from the seed, and every chain of references from it to "
        f"the seed passes through the {len(s['chain'])} declarations between. With `{last[BOUND]}` taken out of "
        "the graph it does not reach the seed at all.",
        f"Of the {num(root['under'])} declarations under it, {s['using']} use the seed: the ones drawn here. "
        f"The other {num(s['only_through'] - 1)} it reaches only through the seed are what lies under the seed "
        "and under nothing else below the theorem.",
        "An instance named `inst…` has no line of its own: Lean named it from an `instance` line (T43).",
    ], accent="amber", size=13.5) + 16
    rows = [[gln.fit(d["name"], 700, 12.5), d["where"] if d["where"] != "unplaced" else "no line of its own",
             f"{len(d['theorems'])} of the {len(ths)}"] for d in tg[SEED]["direct"]]
    c.text(X0, yl + 14, f"The {len(rows)} declarations that refer to `{last[SEED]}` directly", 14, bold=True)
    yl += 26
    yl += c.table(X0, yl, [("Direct user", 560, {"mono": True}), ("File", 440), ("Under how many theorems", 180)],
                  [[gln.fit(r[0], 540, 12.5), r[1], r[2]] for r in rows], size=12.5)

    XR = X0 + LW + G
    yr = y2 + c.heading(XR, y2, f"What `Claim` is written in: {len(quoted)} definitions of one file")
    order = sorted(quoted.values(), key=lambda b: b.line)
    path = order[0].path
    n_lines = sum(len(b.lines) for b in order) + len(order) - 1
    c.text(XR, yr + 12, gln.at(path, text=path) + f" · lines {order[0].line} to {order[-1].end}, the declarations "
           "it takes to state the seed", 12.5, "muted")
    yr += 44
    panel(XR, yr, RW, n_lines)
    qy = yr
    for b in order:
        qy += quote(XR + 12, qy, b, RW - 24) + LEAD
    yr += n_lines * LEAD + 6
    n_rest = len(tg[SEED]["stated_in"]["project"]) - len(quoted)
    yr += c.para(XR, yr, RW, f"Quoted as the file has them, each line linked to its line. The other {n_rest} of "
                 f"the {len(tg[SEED]['stated_in']['project'])} declarations of the project it takes to state "
                 "the seed are proofs Lean set apart from these definitions (names ending `_proof_1`). "
                 "**Nothing here says what the statement means**: the text is quoted, not read.", 12.5, "muted")
    y = max(yl, yr) + 30

    # ---- band 3: the theorems
    y += c.heading(X0, y, f"3. From each of the {len(ths)} theorems: {len(reached)} reach the seed")
    rows = []
    for r in ths:
        t = r["to"]
        name = f"`{IDS[r['name']]}` `{r['name']}`"
        if not t[SEED]:
            rows.append({"cells": [name, num(r["under"]), "not reached", "", "", "", "", "not reached",
                                   "not reached"], "dash": True})
            continue
        sd = t[SEED]
        chain = " → ".join(f"`{cn['name']}`" for cn in sd["chain"]) or "none but the theorem"
        cells = [name, num(r["under"]), f"{sd['distance']} away",
                 f"{num(sd['using'])} · {100 * sd['using'] / r['under']:.2f}%", chain, num(sd["only_through"]),
                 "still reached" if sd["apart"] else "not reached",
                 f"{t[BOUND]['distance']} away · {num(t[BOUND]['using'])} use it",
                 f"{t[RH]['distance']} away · {num(t[RH]['using'])} use it" if t[RH] else "not reached"]
        rows.append({"cells": cells, "accent": "amber"} if sd["chain"] else cells)
    cols = [("Theorem", 440), ("Under it", 110), (f"`{last[SEED]}`", 100), ("Under it, using the seed", 170),
            ("Gates on every way to the seed", 0), ("Reached through the seed alone", 150),
            ("With the other two taken out", 150), (f"`{last[BOUND]}`", 230), (f"`{last[RH]}`", 230)]
    rest = WW - sum(w for _, w in cols)
    cols = [(t, w or rest) for t, w in cols]
    y += c.table(X0, y, cols, rows, size=12.5) + 14
    y += c.legend(X0, y, [("box", "amber", "a declaration other than the theorem stands on every way to the seed"),
                          ("box", "grey", "no such declaration: the seed is reached by ways that share nothing "
                           "but their ends")], title="Rows") + 26

    # ---- band 4: the direct users of the other two
    y += c.heading(X0, y, f"4. The declarations that refer to `{last[BOUND]}` and to `{last[RH]}` directly")
    cw = (WW - 2 * G) / 3
    ncol = [("Direct user", cw - 170, {"mono": True}), ("Under how many theorems", 170)]

    def user_rows(ds):
        return [[gln.fit(d["name"], cw - 200, 12.5), f"{len(d['theorems'])} of the {len(ths)}"] for d in ds]

    db, dr = tg[BOUND]["direct"], tg[RH]["direct"]
    half = -(-len(dr) // 2)
    c.text(X0, y + 14, f"`{last[BOUND]}`: {len(db)}", 14, bold=True)
    c.text(X0 + cw + G, y + 14, f"`{last[RH]}`: {len(dr)}", 14, bold=True)
    y += 26
    hh = [c.table(X0, y, ncol, user_rows(db), size=12.5),
          c.table(X0 + cw + G, y, ncol, user_rows(dr[:half]), size=12.5),
          c.table(X0 + 2 * (cw + G), y, ncol, user_rows(dr[half:]), size=12.5)]
    y += max(hh) + 30

    # ---- band 5: what it adds up to
    y += c.heading(X0, y, "5. What it adds up to")
    q = (WW - 3 * G) / 4
    no_rh = [r["name"] for r in reached if not r["to"][RH]]
    shares = [100 * r["to"][SEED]["using"] / r["under"] for r in reached]
    free = [r for r in reached if not r["to"][SEED]["chain"]]
    onlys = sorted({r["to"][SEED]["only_through"] for r in free})
    cards = [
        (f"{len(reached)} of {len(ths)} reach the seed", "green", [
            f"`{last[SEED]}` lies under {len(reached)} of the {len(ths)} theorems, and `{last[BOUND]}` under the "
            f"same {len(reached)}. `{last[RH]}` lies under {len(reached) - len(no_rh)}: "
            + ", ".join(f"`{n}`" for n in no_rh) + " reaches the bound and not that theorem.",
            "The other " + str(len(not_reached)) + " reach none of the three: "
            + ", ".join(f"`{n}`" for n in not_reached) + ".",
            f"All {len(tg[SEED]['direct'])} direct users of the seed lie under each theorem that reaches it.",
        ]),
        ("Shared by many ways, a gate for one theorem", "amber", [
            f"Under a theorem that reaches it, between {min(shares):.2f}% and {max(shares):.2f}% of the "
            "declarations use the seed.",
            f"For {len(free)} of the {len(reached)} no declaration but the theorem stands on every way to the "
            f"seed, and the seed is the only way to {' or '.join(num(o) for o in onlys)} declarations, of the "
            f"{num(tg[SEED]['under']['all'])} under it. For all {len(reached)} the seed is still reached with "
            f"`{last[RH]}` and `{last[BOUND]}` taken out.",
            f"For `{last[RH]}` itself there is one way, drawn in band 2. That the seed is a shared ingredient "
            "of the wider proofs and a gate only for that theorem is **this poster's reading** of these counts.",
        ]),
        ("No statement takes any of the three", "blue", [
            f"By T33's rule for what it takes to state a declaration, none of the three is needed to state any "
            f"of the {len(ths)} theorems: each is reached through proofs.",
            f"`{last[RH]}` is stated in the library alone. That says its statement does not rest on the "
            "project's definitions; it does not say the proof is right, which is the kernels' finding (F1).",
            "The axioms under each of the three are the three T1 records, and no other.",
        ]),
        ("What this is not", "grey", [
            "Not a claim that a theorem needs the seed: reach is a fact about these terms. Not a claim that the "
            "seed is new, or true: no kernel is run here.",
            "The three names are chosen, so what is not asked is not shown: another declaration might be reached "
            "by as many theorems.",
            "Counts are by declaration. T1's band 5 shows that a count by declaration line of the export, which "
            "takes an inductive type with its constructors as one, gives other figures from the same references.",
        ]),
    ]
    h = max(c.card(0, 0, q, tt, b, acc, draw=False, size=13.5) for tt, acc, b in cards)
    for i, (tt, acc, b) in enumerate(cards):
        c.card(X0 + i * (q + G), y, q, tt, b, acc, h=h, size=13.5)
    return c
