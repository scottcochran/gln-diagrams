"""R1 — The theorems of the challenge: what `Results` states, which theorems restate others, and what was checked.

The comparator challenge names the theorems of the namespace `Results`; each is stated in `Challenge.lean` with
`sorry` and proved in `Results/*.lean`. This poster draws one card for each, in the order the challenge states
them. Band 1 is the five theorems whose statement is the conjunction of other theorems' statements (`type_of%`),
with an arrow from each theorem restated. Band 2 is the rest. Band 3 is the verdict of each check Andrew
Sutherland's page reports on the library. The build fails if the theorems, their clause counts, their lines, the
restatements, the proof citations or the verdicts differ from what is recorded here, if a statement differs
between the challenge and the source, or if the page counts or places a theorem otherwise than the checkout."""
import collections

import gln
import lib
from gln import at, num
from lib import Canvas

ID, SLUG = "R1", "results"

W = 3200
G = 28
NCOLS = 8
N_THEOREMS = 29
# The clauses of each theorem that restates no other, by gln.clauses' rule; the page gives the same numbers.
COUNTS = {
    "words": 21, "cusp_forms_are_covers": 3, "ramanujan_selberg": 6, "riemann_hypothesis_standard_and_pairs": 14,
    "base_change_induction_strong_artin": 9, "purity_and_riemann_hypothesis": 6,
    "eigenvalue_one_quarter_implies_artin": 8, "cusp_forms_equiv_irreducible_representations": 17,
    "functoriality_all_representations": 12, "galois_to_automorphic": 5,
    "riemann_hypothesis_automorphic_and_sato_tate": 16, "automorphic_to_galois": 13,
    "arithmetic_representations_de_rham": 4, "weight_monodromy_theorem": 4, "artin_type_implies_artin": 6,
    "weights_zero_one_iff_abelian_varieties": 9, "hasse_weil_smooth_proper": 9, "section_conjecture_theorem": 62,
    "p_curvature_theorem": 12, "points_are_zeros_definition": 4, "shtukas_definition": 3, "periodRings": 2,
    "arthurForm": 5, "genericTempered": 1,
}
# (restated, restating): the statement of the second is the conjunction of the statements of the firsts.
EXPECTED = [
    ("ramanujan_selberg", "ramanujan"),
    ("purity_and_riemann_hypothesis", "riemannForMotives"), ("galois_to_automorphic", "riemannForMotives"),
    ("hasse_weil_smooth_proper", "riemannForMotives"),
    ("galois_to_automorphic", "automorphyOfMotives"), ("hasse_weil_smooth_proper", "automorphyOfMotives"),
    ("riemann_hypothesis_standard_and_pairs", "grandRiemann"),
    ("riemann_hypothesis_automorphic_and_sato_tate", "grandRiemann"),
    ("eigenvalue_one_quarter_implies_artin", "eigenvalueOneQuarter"), ("artin_type_implies_artin", "eigenvalueOneQuarter"),
]
# (cited, citing): the proof term of the second names the first, and its statement does not restate it.
CITES = [("purity_and_riemann_hypothesis", "arithmetic_representations_de_rham")]
VERDICTS = {
    "challenge export": "pass", "comparator": "pass", "con-leche --compare": "pass",
    "con-ron --compare": "no verdict", "Lean paranoid": "pass", "nanoda": "pass", "con-leche": "pass",
    "con-ron": "no verdict",
}
ACCENT = {"Results/Main.lean": "blue", "Results/Definitions.lean": "teal", "Results/Beyond.lean": "brown"}
LANE = ["violet", "pink", "amber", "green", "red"]     # one colour per restating theorem, so crossing arrows read


def check(g):
    ts = g.theorems
    if len(ts) != N_THEOREMS:
        raise ValueError(f"R1: comparator.json names {len(ts)} theorems of Results, N_THEOREMS says {N_THEOREMS}")
    counts = {t.name: len(t.clauses) for t in ts if not t.composite}
    if counts != COUNTS:
        diff = sorted(k for k in set(counts) | set(COUNTS) if counts.get(k) != COUNTS.get(k))
        raise ValueError(f"R1: clause counts differ from COUNTS for {diff}: "
                         f"{[(k, counts.get(k), COUNTS.get(k)) for k in diff]}; re-read those statements")
    restated = sorted((p, t.name) for t in ts if t.composite for p in t.parts)
    if restated != sorted(EXPECTED):
        raise ValueError(f"R1: restatements are {restated}, EXPECTED says {sorted(EXPECTED)}; re-read the "
                         "`type_of%` statements of Results/Main.lean")
    half = [t.name for t in ts if t.parts and not t.composite]
    if half:
        raise ValueError(f"R1: {half} take the type of a theorem inside a larger statement; the poster draws only "
                         "whole restatements")
    cites = sorted((u, t.name) for t in ts for u in t.cites if (u, t.name) not in EXPECTED)
    if cites != sorted(CITES):
        raise ValueError(f"R1: proofs cite {cites} beyond the restatements, CITES says {sorted(CITES)}")
    for t in ts:
        if not t.identical or t.ch_proof != "sorry":
            raise ValueError(f"R1: {t.name}: its statement in Challenge.lean:{t.ch_line} is not character for "
                             f"character the one in {t.file}:{t.line}, or the challenge gives it a proof")
    # the page against the checkout
    page = {p["name"]: p for p in g.page["theorems"]}
    if list(page) != [f"{gln.NS}.{t.name}" for t in ts]:
        raise ValueError("R1: the page lists other theorems than comparator.json, or in another order")
    for t in ts:
        p = page[f"{gln.NS}.{t.name}"]
        if p["line"] != t.ch_line or p["clauses"] != (None if t.composite else len(t.clauses)) \
                or (p["parts"] or []) != (t.parts if t.composite else []):
            raise ValueError(f"R1: the page says of {t.name}: {p}; the checkout gives line {t.ch_line}, "
                             f"{len(t.clauses)} clauses, parts {t.parts}")
    verdicts = {c["name"]: c["verdict"] for c in g.page["checks"]}
    if verdicts != VERDICTS:
        raise ValueError(f"R1: the page's verdicts are {verdicts}, VERDICTS says {VERDICTS}; re-read band 3")
    st = g.page["status"]
    n = collections.Counter(verdicts.values())
    if (st["passed"], st["running"], st["no_verdict"], st["of"]) != (n["pass"], n["running"], n["no verdict"],
                                                                     len(verdicts)):
        raise ValueError(f"R1: the page's summary {st} does not count its own table {dict(n)}")


def roots(g, t):
    """The first components of the names a theorem's clauses are instances of, by count then name."""
    n = collections.Counter()
    for h in t.heads:
        n[h.split(".")[0] if h and gln.defined_at(g, h) else "other"] += 1
    return sorted(n.items(), key=lambda kv: (kv[0] == "other", -kv[1], kv[0]))


def card(c, g, t, x, y, w, h=None, draw=True):
    acc = "violet" if t.composite else ACCENT[t.file]
    pad, cy = 14, y + 14
    inner = w - 2 * pad
    lines = []
    if t.composite:
        lines.append("restates " + ", ".join(f"`{p}`" for p in t.parts))
    else:
        lines.append(" · ".join(f"{k} {n}" for k, n in roots(g, t)))
    body = [lib.wrap(s, inner, 12) for s in lines]
    hh = 14 + 20 + 30 + 20 + sum(len(b) for b in body) * 17 + 12
    if not draw:
        return hh
    h = h or hh
    gln.anchored(c, t.name, x, y, w, h, acc)
    c.rect(x, y, w, h, acc)
    c.add(lib.render_line(x + pad, cy + 12, [(t.name, "mb", None)], 13, acc))
    cy += 22
    label = f"{len(t.parts)} restated" if t.composite else f"{len(t.clauses)} clause{'s' if len(t.clauses) != 1 else ''}"
    c.pill(x + pad, cy, label, acc, 11.5)
    cy += 30
    c.text(x + pad, cy + 11, f"{at(gln.CHALLENGE, t.ch_line, t.ch_end)}  {at(t.file, t.line, t.end)}", 12, "muted")
    cy += 21
    for b in body:
        for ln in b:
            c.add(lib.render_line(x + pad, cy + 11, ln, 12, "muted"))
            cy += 17
    c.add("</g>")
    return h


def build():
    g = gln.load()
    check(g)
    ts, page = g.theorems, g.page
    composites = [t for t in ts if t.composite]
    first = {}                               # the restated theorems, grouped under the first that restates them
    for i, t in enumerate(composites):
        for p in t.parts:
            first.setdefault(p, i)
    parts = sorted((t for t in ts if t.name in first), key=lambda t: (first[t.name], ts.index(t)))
    rest = [t for t in ts if not t.composite and t not in parts]
    n_clauses = sum(len(t.clauses) for t in ts if not t.composite)
    per_file = collections.Counter(t.file for t in ts)
    st = page["status"]

    c = Canvas(ID, f"The {len(ts)} theorems of the challenge: what `Results` states, which theorems restate others, "
               "and what has been checked",
               f"`comparator.json` names {num(len(g.names))} theorems; {len(ts)} are in the namespace `Results`, and "
               "they are the ones a reader is meant to read. Each is stated in `Challenge.lean` with `sorry` and "
               f"proved in the library: {', '.join(f'{n} in `{f}`' for f, n in sorted(per_file.items(), key=lambda kv: -kv[1]))}. "
               f"All {len(ts)} statements are character for character the same in the two files. "
               f"**Band 1**: {len(composites)} theorems state nothing new: each is the conjunction of the statements "
               f"of others (`type_of%`), {len(parts)} theorems in all, drawn under them with an arrow to each "
               f"restatement. **Band 2**: the other {len(rest)}. The {len(ts) - len(composites)} theorems that restate "
               f"no other are conjunctions of {n_clauses} clauses, each a proposition the challenge file defines; "
               "a card gives the count, the lines, and the namespaces of the propositions its clauses name. "
               f"R2 lists every clause. **Band 3**: the {st['of']} checks of the library reported at "
               f"{page['updated']}. " + gln.NOT_BUILT,
               W, f"`{gln.REPO}` at {gln.short(g.commit)} (`Challenge.lean`, `comparator.json`, `Results/Main.lean`, "
               "`Results/Definitions.lean`, `Results/Beyond.lean`); band 3 from "
               f"[[@{page['url']}|{page['title']}]], {page['author']}, as updated {page['updated']} and read by "
               "`tools/read-page.py`. The clause counts and the namespaces are the diagram's own reading of the "
               f"statements, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}; the page checks {gln.short(g.checked)}, "
                     f"from which only {', '.join(g.changed)} differs")
    X0 = c.x0
    cw = (c.x1 - c.x0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (cw + G)

    # ---- band 1
    y = c.y
    y += c.heading(X0, y, f"1. {len(composites)} theorems that restate others, and the {len(parts)} they restate")
    hc = max(card(c, g, t, 0, 0, cw, draw=False) for t in composites)
    hp = max(card(c, g, t, 0, 0, cw, draw=False) for t in parts)
    col = {t.name: i for i, t in enumerate(parts)}
    place = {}
    for t in composites:                     # over the middle of its parts, moved right past the one before
        cols = sorted(col[p] for p in t.parts)
        place[t.name] = (cols[0] + cols[-1]) / 2
    xs, last = {}, -1.0
    for t in composites:
        xs[t.name] = max(place[t.name], last + 1)
        last = xs[t.name]
    y1 = y
    lanes = y1 + hc + 20
    y2 = lanes + 16 * len(composites) + 26
    users = collections.defaultdict(list)
    for u, s in EXPECTED:
        users[u].append(s)
    for i, t in enumerate(composites):
        card(c, g, t, colx(xs[t.name]), y1, cw, hc)
    for t in parts:
        card(c, g, t, colx(col[t.name]), y2, cw, hp)
    for i, t in enumerate(composites):
        n = len(t.parts)
        for k, p in enumerate(sorted(t.parts, key=lambda p: col[p])):
            us = users[p]
            xa = colx(col[p]) + cw / 2 + (us.index(t.name) - (len(us) - 1) / 2) * 26
            xb = colx(xs[t.name]) + cw / 2 + (k - (n - 1) / 2) * 26
            gln.elbow(c, xa, y2, xb, y1 + hc, lanes + 16 * i, LANE[i])
    y = y2 + hp

    # ---- band 2
    cite_lane = y + 22
    y += 52
    y += c.heading(X0, y, f"2. The other {len(rest)} theorems")
    hr = max(card(c, g, t, 0, 0, cw, draw=False) for t in rest)
    pos = {}
    for i, t in enumerate(rest):
        r, k = divmod(i, NCOLS)
        pos[t.name] = (colx(k), y + r * (hr + G))
        card(c, g, t, *pos[t.name], cw, hr)
    for u, s in CITES:
        gln.elbow(c, colx(col[u]) + cw / 2, y2 + hp, pos[s][0] + cw / 2, pos[s][1], cite_lane, "grey", dash="6 4")
    y += ((len(rest) - 1) // NCOLS + 1) * (hr + G) - G + 30
    y += c.legend(X0, y, [("box", "blue", "stated and proved in `Results/Main.lean`"),
                          ("box", "violet", "restates other theorems"),
                          ("box", "teal", "`Results/Definitions.lean`"), ("box", "brown", "`Results/Beyond.lean`"),
                          ("arrow", "violet", "the statement at the tail is restated in the one at the head; one "
                           "colour per restating theorem"),
                          ("arrow", "grey", "the proof term at the head names the theorem at the tail", "6 4")]) + 40

    # ---- band 3
    y += c.heading(X0, y, f"3. What has been checked: {st['passed']} of {st['of']} checks passed, "
                   f"{st['no_verdict']} gave no verdict, {st['rejected']} rejected")
    cols = [("Check", 330), ("Tool, as bundled with", 330), ("Verdict", 170), ("Exit code", 130),
            ("Ended (December 2026)", 300), ("The page's reason or note", 640)]
    rows = [{"cells": [k["name"], k["tool"], f"**{k['verdict']}**", "" if k["exit"] is None else str(k["exit"]),
                       k["time"] or "", (k["reason"] or k["note"] or "").replace(" (see below)", "").replace("’", "'")], "accent": gln.verdict_accent(k["verdict"])}
            for k in page["checks"]]
    th = c.table(X0, y, cols, rows)
    tw = sum(w for _, w in cols)
    f1 = lib.POSTERS.get("F1")
    more = f"[[@{f1}#{lib.TOP}|F1]]" if f1 else "F1"
    c.card(X0 + tw + G, y, c.x1 - X0 - tw - G, "What these checks say, and what they do not",
           [f"The checks are of the library at {gln.short(g.checked)}, run on a machine that never received its "
            f"sources, as [[@{page['url']}|the page]] reports them. They concern the {num(len(g.names))} theorems "
            "`comparator.json` names, these among them.",
            "A kernel that passes says the export is a valid Lean environment. A comparison that passes says each "
            "theorem has the statement the challenge gives it. Neither says what a statement means: by the page's "
            f"own account the challenge defines everything its statements use on top of Mathlib, in "
            f"{num(page['challenge']['lines'])} lines, and whether the definitions say what their names suggest is "
            "a question the checks do not answer.",
            f"This band paraphrases the page as read at {page['updated']}; {more} draws the procedure, the files "
            "and what the page says against this checkout."],
           accent="amber", h=th, size=13.5)
    c.ymax = max(c.ymax, y + th)
    return c
