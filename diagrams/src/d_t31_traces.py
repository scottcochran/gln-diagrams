"""T31 — The traces side by side: the 29 theorems of `Results`, each followed down, compared.

T2 to T30 each trace one theorem through the solution export. This poster sets them beside each other from the
same file, `diagrams/src/lean-traces.json`: for each theorem its size, the route to its largest gate, how far down
its declarations lie and where they are declared; then the chains of gates, drawn once each, with the theorems
that share them. The build fails if a chain, the theorems that share it, a way into a chain, a route's length, a
depth or a theorem's main directory differs from what is recorded here."""
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T31", "traces"

W = 3000
G = 32
N_THEOREMS = 29
# The chains of gates, each drawn once: the chain's first gate, how many gates it has, and the theorems whose
# chain ends with it. A chain is shared when it is the end of two theorems' chains.
CHAINS = {
    "ArtinAllFields.EF.heads": (9, [
        "words", "cusp_forms_are_covers", "ramanujan_selberg", "riemann_hypothesis_standard_and_pairs",
        "base_change_induction_strong_artin", "purity_and_riemann_hypothesis",
        "eigenvalue_one_quarter_implies_artin", "cusp_forms_equiv_irreducible_representations",
        "functoriality_all_representations", "galois_to_automorphic",
        "riemann_hypothesis_automorphic_and_sato_tate", "automorphic_to_galois",
        "arithmetic_representations_de_rham", "weight_monodromy_theorem", "artin_type_implies_artin",
        "weights_zero_one_iff_abelian_varieties", "hasse_weil_smooth_proper", "section_conjecture_theorem",
        "ramanujan", "riemannForMotives", "automorphyOfMotives", "grandRiemann", "eigenvalueOneQuarter"]),
    "PCurvatureTheory.grothendieck": (11, ["p_curvature_theorem"]),
    "GaussianFoundations.Points.main": (11, ["points_are_zeros_definition"]),
    "AbelianMotives.shtukas": (17, ["shtukas_definition"]),
    "MainClauses.ArithmeticGeometry.Ring.monodromy": (15, ["periodRings"]),
    "ArthurParameters.Cut.goodAveraging": (23, ["arthurForm", "genericTempered"]),
}
# The gates a theorem's chain has before the chain drawn: its own way in.
ENTRIES = {
    "ramanujan": ["Results.ramanujan_selberg"],
    "arthurForm": ["ArthurParameters.ramanujan_conjecture_arthur_form"],
    "genericTempered": ["ArthurParameters.generic_tempered_of_iwahori_fixed"],
}
# For each theorem: the references from it to its largest gate; the greatest distance of a declaration under it.
ROUTES = {
    "words": 5, "cusp_forms_are_covers": 4, "ramanujan_selberg": 6, "riemann_hypothesis_standard_and_pairs": 6,
    "base_change_induction_strong_artin": 6, "purity_and_riemann_hypothesis": 5,
    "eigenvalue_one_quarter_implies_artin": 5, "cusp_forms_equiv_irreducible_representations": 4,
    "functoriality_all_representations": 6, "galois_to_automorphic": 7,
    "riemann_hypothesis_automorphic_and_sato_tate": 5, "automorphic_to_galois": 4,
    "arithmetic_representations_de_rham": 6, "weight_monodromy_theorem": 7, "artin_type_implies_artin": 6,
    "weights_zero_one_iff_abelian_varieties": 6, "hasse_weil_smooth_proper": 5, "section_conjecture_theorem": 8,
    "p_curvature_theorem": 1, "ramanujan": 1, "riemannForMotives": 6, "automorphyOfMotives": 6, "grandRiemann": 6,
    "eigenvalueOneQuarter": 6, "points_are_zeros_definition": 1, "shtukas_definition": 1, "periodRings": 2,
    "arthurForm": 1, "genericTempered": 1,
}
DEPTHS = {
    "words": 59, "cusp_forms_are_covers": 62, "ramanujan_selberg": 59, "riemann_hypothesis_standard_and_pairs": 59,
    "base_change_induction_strong_artin": 59, "purity_and_riemann_hypothesis": 61,
    "eigenvalue_one_quarter_implies_artin": 60, "cusp_forms_equiv_irreducible_representations": 60,
    "functoriality_all_representations": 60, "galois_to_automorphic": 60,
    "riemann_hypothesis_automorphic_and_sato_tate": 60, "automorphic_to_galois": 59,
    "arithmetic_representations_de_rham": 60, "weight_monodromy_theorem": 60, "artin_type_implies_artin": 60,
    "weights_zero_one_iff_abelian_varieties": 51, "hasse_weil_smooth_proper": 61, "section_conjecture_theorem": 50,
    "p_curvature_theorem": 37, "ramanujan": 60, "riemannForMotives": 61, "automorphyOfMotives": 61,
    "grandRiemann": 60, "eigenvalueOneQuarter": 61, "points_are_zeros_definition": 32, "shtukas_definition": 37,
    "periodRings": 36, "arthurForm": 39, "genericTempered": 44,
}
# The directory that declares the most of what lies under each theorem, where it is not GaussianModel.
TOP_DIRECTORY = {"periodRings": "Functoriality"}


def read(g, A):
    """The chains: each theorem's chain cut into its own way in and the end it shares with another theorem."""
    names = [t.name for t in g.theorems]
    chain = {t: [c["name"] for c in A["traces"][t]["gates"]["chain"]] for t in names}

    def common_end(a, b):
        k = 0
        while k < min(len(a), len(b)) and a[-1 - k] == b[-1 - k]:
            k += 1
        return k

    stem = {}
    for t in names:
        k = max((common_end(chain[t], chain[o]) for o in names if o != t), default=0)
        stem[t] = tuple(chain[t][-k:]) if k else tuple(chain[t])
    groups = {}
    for t in names:
        groups.setdefault(stem[t], []).append(t)
    entries = {t: chain[t][:len(chain[t]) - len(stem[t])] for t in names if len(chain[t]) > len(stem[t])}
    return chain, groups, entries


def check(g, u, A, chain, groups, entries):
    if len(A["traces"]) != N_THEOREMS:
        raise ValueError(f"T31: {len(A['traces'])} traces, N_THEOREMS says {N_THEOREMS}")
    chains = {s[0]: (len(s), ts) for s, ts in groups.items()}
    if chains != CHAINS or entries != ENTRIES:
        raise ValueError(f"T31: the chains are {chains} and the ways in {entries}; CHAINS and ENTRIES say {CHAINS}, "
                         f"{ENTRIES}")
    routes = {t: len(v["route"]) - 1 for t, v in A["traces"].items()}
    depths = {t: len(v["levels"]) - 1 for t, v in A["traces"].items()}
    if routes != ROUTES or depths != DEPTHS:
        diff = sorted(t for t in routes if routes[t] != ROUTES.get(t) or depths[t] != DEPTHS.get(t))
        raise ValueError(f"T31: the routes and depths of {diff} are {[(routes[t], depths[t]) for t in diff]}; ROUTES "
                         f"and DEPTHS say {[(ROUTES.get(t), DEPTHS.get(t)) for t in diff]}")
    tops = {}
    for t, v in A["traces"].items():
        d = v["where"]["directories"]
        top = max(d, key=lambda k: (d[k], k))
        if top != "GaussianModel":
            tops[t] = top
    if tops != TOP_DIRECTORY:
        raise ValueError(f"T31: the theorems whose main directory is not GaussianModel are {tops}, TOP_DIRECTORY "
                         f"says {TOP_DIRECTORY}")
    big = sorted(t["name"] for t in u["theorems"] if t["closure"]["project"] > 1_000_000)
    body = max(groups.values(), key=len)
    if sorted(body) != big:
        raise ValueError("T31: the theorems on the most shared chain are no longer the theorems T1 finds on the "
                         "common body; re-read the first card")
    for s, ts in groups.items():                            # one chain, drawn once: its gates in the same order
        for t in ts:
            if tuple(chain[t][len(chain[t]) - len(s):]) != s:
                raise ValueError(f"T31: the chain of {t} does not end with the chain it is drawn under")


def build():
    g = gln.load()
    u = gln.load_uses(g)
    A = gln.load_traces(g)
    chain, groups, entries = read(g, A)
    check(g, u, A, chain, groups, entries)
    IDS = tracing.ids(g)
    ts = [t.name for t in g.theorems]
    T = A["traces"]
    body = max(groups.values(), key=len)
    apart = [t for t in ts if t not in body]
    c = Canvas(ID, f"The traces side by side: the {N_THEOREMS} theorems of `Results`, each followed down",
               "T2 to T30 each follow one theorem through the solution export; this poster sets them beside each "
               "other. A declaration **refers** to each constant its statement or proof mentions; a **gate** is a "
               "declaration every chain of references from the theorem to what is behind it must pass through. "
               "**Rows**: each theorem with its trace's poster, what lies under it, the route to its largest gate, "
               "how far down its declarations lie, and the directories that declare them. **Below**: the chains "
               "of gates, each drawn once, with the theorems that share it. **This reads which constants the "
               "terms mention; it is not a kernel and checks no proof.** " + gln.NOT_BUILT,
               W, "`diagrams/src/lean-traces.json`, written by `tools/lean-deps/trace.py` from the export of "
               f"`{gln.REPO}` at {gln.short(A['export']['library_commit'])}, as T2 to T30 read it; the files that "
               f"declare each name, {gln.LEXICAL}, at {gln.short(A['declared_at'])}.",
               state=f"State drawn: the export of {gln.REPO} at {gln.short(A['export']['library_commit'])}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: the rows
    y += c.heading(X0, y, "1. Each theorem: what lies under it, its largest gate, how far down, and where")
    dirs = sorted(g.tree["areas"]) + ["unplaced"]
    deepest = max(DEPTHS.values())
    xi, xn, xu, xr, xg = X0, X0 + 50, X0 + 400, X0 + 520, X0 + 590
    xl = X0 + 800
    lw = 11.5
    xd = xl + (deepest + 1) * lw + 40
    dw = (c.x1 - xd) / len(dirs)
    head_h, row = 150, 26
    my = y + head_h
    for x, s in ((xi, "trace"), (xn, "theorem"), (xu, "under it"), (xr, "route"), (xg, "largest gate: its share")):
        c.text(x, my - 12, s, 12, "faint")
    c.text(xl, my - 30, "declarations by distance from the theorem (darker: more, to the row's own scale)", 12,
           "faint")
    for k in range(0, deepest + 1, 10):
        c.text(xl + (k + 0.5) * lw, my - 10, str(k), 11, "faint", anchor="middle")
    for j, dn in enumerate(dirs):
        cx = xd + j * dw + dw / 2
        c.add(f'<text transform="translate({cx + 4:.1f} {my - 10:.1f}) rotate(-50)" font-family="{lib.MONO}" '
              f'font-size="11.5" {lib.fill("muted")}>{"no rule places it" if dn == "unplaced" else dn}</text>')
    for i, t in enumerate(ts):
        tr = T[t]
        yy = my + i * row
        un = tr["under"]
        if t in apart:
            c.add(f'<rect x="{X0 - 6:.1f}" y="{yy:.1f}" width="{WW + 12:.1f}" height="{row}" {lib.fill("panel")}/>',
                  yy + row)
        c.text(xi, yy + 18, f"`{IDS[t]}`", 12.5)
        c.text(xn, yy + 18, f"`{gln.fit(t, 340, 12.5)}`", 12.5)
        c.text(xu + 100, yy + 18, num(un["all"]), 12.5, "muted", anchor="end")
        c.text(xr + 30, yy + 18, str(ROUTES[t]), 12.5, "muted", anchor="end")
        gate = tr["gates"]["chain"][0]
        frac = gate["gates"] / un["all"]
        c.add(f'<rect x="{xg:.1f}" y="{yy + 7:.1f}" width="{max(130 * frac, 1.5):.1f}" height="12" rx="2" '
              f'{lib.fs("amber", "amber")} stroke-width="1"/>', yy + 19)
        c.text(xg + 140, yy + 18, f"{100 * gate['gates'] // un['all']}%", 12.5, "muted")
        lv = [x["project"] + x["library"] for x in tr["levels"]]
        top = max(lv)
        for k, v in enumerate(lv):
            c.add(f'<rect x="{xl + k * lw:.1f}" y="{yy + 4:.1f}" width="{lw - 1:.1f}" height="{row - 8}" '
                  f'{lib.fill("blue")} fill-opacity="{max(v / top, 0.04):.2f}"/>', yy + row)
        d = tr["where"]["directories"]
        for j, dn in enumerate(dirs):
            v = d.get(dn, 0)
            if not v:
                continue
            pc = 100 * v // un["project"]
            x = xd + j * dw
            tok, ink, st = ("blue-t", "blue", "b") if pc >= 20 else ("bg", "ink", "r") if pc >= 5 else \
                ("bg", "faint", "r")
            if pc >= 20:
                c.add(f'<rect x="{x + 1:.1f}" y="{yy + 2:.1f}" width="{dw - 2:.1f}" height="{row - 4}" rx="3" '
                      f'{lib.fs(tok, ink)} stroke-width="1"/>', yy + row)
            c.add(lib.render_line(x + dw / 2, yy + 18, [(str(pc) if pc else "<1", st, None)], 12, ink,
                                  anchor="middle"))
    c.blocks.append((X0, y, c.x1, my + len(ts) * row, "table traces"))
    y = my + len(ts) * row + 14
    y += c.para(X0, y + 14, WW, f"**trace**: the theorem's own poster. **under it**: the declarations reached from "
                "the theorem. **route**: the references from the theorem to its largest gate. **share**: how much "
                "of what lies under the theorem that gate stands before. **directories**: the share, in % rounded "
                "down, of the project's declarations under the theorem that each directory declares; framed at "
                f"20% or more. The {len(apart)} shaded rows are the theorems off the most shared chain.", 12.5,
                "muted") + 30

    # ---- band 2: the chains
    y += c.heading(X0, y, f"2. The chains of gates, each drawn once: {len(groups)} chains under {N_THEOREMS} "
                   "theorems")
    cols = sorted(groups.items(), key=lambda e: (-len(e[1]), min(ts.index(t) for t in e[1])))
    cw = (WW - (len(cols) - 1) * 20) / len(cols)
    bh, bg = 40, 8
    y0 = y
    ybot = y
    for j, (stem, who) in enumerate(cols):
        x = X0 + j * (cw + 20)
        yy = y0
        plain = [t for t in who if t not in entries]
        lines = []
        if plain:
            lines.append(("enter at its first gate: " if len(who) > len(plain) else "")
                         + " ".join(f"`{IDS[t]}`" for t in sorted(plain, key=lambda t: int(IDS[t][1:]))))
        if len(who) == 1:
            lines = [f"`{IDS[who[0]]}` `{gln.fit(who[0], cw - 60, 12)}`"]
        hh = 0
        for s in lines:
            hh += c.para(x, yy + hh + 14, cw, s, 12, "ink")
        yy += max(hh, 20) + 24
        for t in who:
            if t in entries:
                for nm in entries[t]:
                    ns, _, last = nm.rpartition(".")
                    c.rect(x, yy, cw, bh, "grey", dash="5 4")
                    c.text(x + 10, yy + 15, f"`{IDS[t]}` enters through", 10.5, "faint")
                    c.text(x + 10, yy + 31, f"`{gln.fit(last, cw - 20, 12)}`", 12, bold=True)
                    yy += bh + bg
        for k, nm in enumerate(stem):
            ns, _, last = nm.rpartition(".")
            sizes = []
            for t in who:
                cc = T[t]["gates"]["chain"]
                sizes.append(cc[len(cc) - len(stem) + k]["gates"])
            c.rect(x, yy, cw, bh, "amber")
            c.text(x + 10, yy + 15, gln.fit(ns, cw - 20, 10.5), 10.5, "faint")
            rng = num(sizes[0]) if min(sizes) == max(sizes) else f"{num(min(sizes))} to {num(max(sizes))}"
            wr = lib.width(rng, 11.5, "r")
            c.text(x + 10, yy + 31, f"`{gln.fit(last, cw - 34 - wr, 12)}`", 12, bold=True)
            c.text(x + cw - 10, yy + 31, rng, 11.5, "muted", anchor="end")
            yy += bh + bg
        ybot = max(ybot, yy)
    y = ybot + 6
    y += c.legend(X0, y, [("box", "amber", "a gate of the chain, with the declarations it stands before (a range "
                           "where the theorems differ); each gate is the largest gate behind the one above it"),
                          ("box", "grey", "a theorem's own gate before it joins the chain")],
                  title="Boxes", maxw=WW) + 26

    # ---- band 3: what it adds up to
    y += c.heading(X0, y, "3. What the comparison says")
    q = (WW - 3 * G) / 4
    shares = [100 * T[t]["gates"]["chain"][0]["gates"] // T[t]["under"]["all"] for t in body if t not in entries]
    rb = [ROUTES[t] for t in body if t not in entries]
    db, da = [DEPTHS[t] for t in body], [DEPTHS[t] for t in apart]
    gm = [100 * T[t]["where"]["directories"].get("GaussianModel", 0) // T[t]["under"]["project"] for t in ts]
    gmb = [v for t, v in zip(ts, gm) if t in body]
    gma = {t: v for t, v in zip(ts, gm) if t in apart}
    pair = next((who for s, who in cols if len(who) == 2), None)
    cards = [
        (f"One chain under {len(body)} theorems", "amber", [
            f"**{len(body)} theorems** have the same {len(cols[0][0])} gates, in the same order, at the end of "
            f"their chain; for {len(body) - sum(1 for t in body if t in entries)} it is the whole chain. Its first "
            f"gate stands before {min(shares)}% to {max(shares)}% of what lies under each of those.",
            "They differ above it: the route from theorem to first gate is "
            f"{min(rb)} to {max(rb)} references long. " + "".join(
                f"`{t}` reaches the chain through `{entries[t][0]}`, which it restates. " for t in body
                if t in entries),
            "They are the theorems T1 finds on one common body, and the build checks that they are. That the "
            "chain is one part of the library all of them rest on is this poster's reading; a gate is a fact "
            "about what terms mention, not a step of an argument.",
        ]),
        (f"{len(apart)} with chains of their own", "blue", [
            ", ".join(f"`{t}`" for t in apart) + ".",
            (f"`{pair[0]}` and `{pair[1]}` each enter by a gate of their own and then share "
             f"{len(next(s for s, w in cols if w == pair))} gates. " if pair else "")
            + f"The other {len(apart) - (2 if pair else 0)} share no gate of their chain with any theorem.",
            "Their routes are short: the largest gate is "
            f"{min(ROUTES[t] for t in apart)} or {max(ROUTES[t] for t in apart)} references from the theorem.",
        ]),
        ("How far down", "grey", [
            f"On the shared chain, declarations lie up to {min(db)} to {max(db)} references below the theorem; "
            f"under the other {len(apart)}, up to {min(da)} to {max(da)}.",
            "The strips are nearly the same under the theorems of the shared chain, as they must be where what "
            "lies under them is nearly the same. " + ", ".join(f"`{t}`" for t in body if DEPTHS[t] < 55)
            + " end sooner, before 55.",
        ]),
        ("Where", "grey", [
            f"Under the {len(body)} theorems of the shared chain, `GaussianModel` declares {min(gmb)}% to "
            f"{max(gmb)}% of the project's declarations, more than any other directory.",
            "Under the others: " + ", ".join(
                f"`{t}` {v}%" for t, v in gma.items() if t not in TOP_DIRECTORY) + " in `GaussianModel`; "
            + "; ".join(f"`{t}` has most in `{d}`" for t, d in TOP_DIRECTORY.items()) + ".",
            "A declaration's directory is found from its name by a rule (T2), not read from Lean.",
        ]),
    ]
    h = max(c.card(0, 0, q, tt, b, acc, draw=False, size=13.5) for tt, acc, b in cards)
    for i, (tt, acc, b) in enumerate(cards):
        c.card(X0 + i * (q + G), y, q, tt, b, acc, h=h, size=13.5)
    return c
