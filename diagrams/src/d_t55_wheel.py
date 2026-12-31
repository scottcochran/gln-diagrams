"""T55 — Depth as geometry: every declaration under the 29 theorems on one wheel, rings by distance from them,
sectors by directory.

The theorems of `Results` sit at the centre. A declaration's ring is the least number of references from any of
them to it, as the export gives references; its sector is the top-level directory of its file, with one sector
for the library and one for what no rule places. There are 2.3 million declarations, so a cell is not a dot: it
is shaded by how many declarations it holds, and says how many. The declarations the trace posters name (each
theorem's route to its first gate, and its chain of gates) are few enough to draw: each is a dot in its cell, and
each theorem's route and chain are traced through the rings. `tools/lean-deps/depth.py` computes the distances.
The build fails if the totals, the depth, a sector's total or farthest ring, the fullest ring, the names marked or
the theorem nearest to the most differ from what is recorded here."""
import collections
import math

import gln
import lib
from gln import num
from lib import Canvas, escape

ID, SLUG = "T55", "wheel"

W = 3400
G = 36
R0, DR = 150, 22          # the radius of the centre disc (ring 0) and the width of a ring
GAP = 0.10                # the angle left open at the top for the ring numbers
MIN = 0.30                # the least angle of a sector before the sectors are scaled to fill the circle
SIDE = 0.38               # the share of a sector's angle, at each edge, that dots may stand in
PITCH = 8                 # the least arc between two dots of one cell, in pixels
NS = 9.5                  # the size of the counts in the cells
TOTALS = {"all": 2349684, "project": 2102982, "library": 246702, "not_under": 26125}
DEPTH = 48                # the farthest ring
PEAK = (12, 184980)       # the fullest ring and what it holds
# Declarations per sector; `not placed` is the tool's `several` and `unplaced` together.
SECTORS = {"Results": 26593, "Motives": 24926, "ZilberPink": 10157, "PadicHodgeTheory": 4117, "PCurvature": 12544,
           "AutomorphicForms": 86789, "AbelianVarieties": 37303, "AnabelianGeometry": 312251,
           "GaussianModel": 537089, "Functoriality": 278959, "AbcConjecture": 69954, "ForMathlib": 8534,
           "ArtinConjecture": 385342, "AlgebraicGeometry": 66249, "Reciprocity": 216887, "library": 246702,
           "not placed": 25288}
# The farthest ring each sector reaches.
FARTHEST = {"Results": 15, "Motives": 21, "ZilberPink": 16, "PadicHodgeTheory": 29, "PCurvature": 20,
            "AutomorphicForms": 26, "AbelianVarieties": 29, "AnabelianGeometry": 32, "GaussianModel": 36,
            "Functoriality": 38, "AbcConjecture": 40, "ForMathlib": 34, "ArtinConjecture": 39,
            "AlgebraicGeometry": 43, "Reciprocity": 33, "library": 48, "not placed": 40}
N_MARKS = 145             # names on a route or a chain of lean-traces.json, the 29 theorems among them
NEAREST = ("cusp_forms_equiv_irreducible_representations", 1090167)   # the theorem nearest to the most

LAST = ["library", "not placed"]


def sector_id(s):
    """The id of a sector's row in the table of sectors, which the sector's name on the rim opens."""
    return "s-" + s.replace(" ", "-")
ACCENT = {"library": "grey", "not placed": "brown"}


def read(g):
    traces = gln.load_traces(g)
    a = gln.load_depth(g, traces)
    cells = []
    for row in a["cells"]:
        r = collections.Counter()
        for k, v in row.items():
            r["not placed" if k in ("several", "unplaced") else k] += v["all"]
        cells.append(dict(r))
    totals = collections.Counter()
    for r in cells:
        totals.update(r)
    mean = {s: sum(d * r.get(s, 0) for d, r in enumerate(cells)) / totals[s] for s in totals}
    order = sorted((s for s in totals if s not in LAST), key=lambda s: (mean[s], s)) + LAST
    far = {s: max(d for d, r in enumerate(cells) if r.get(s)) for s in order}
    rings = [sum(r.values()) for r in cells]
    # each theorem's path: itself, its route, its chain
    paths = {}
    for t in g.theorems:
        tr = traces["traces"][t.name]
        seq = []
        for e in tr["route"] + tr["gates"]["chain"]:
            if not seq or seq[-1] != e["name"]:
                seq.append(e["name"])
        paths[t.name] = seq or [gln.NS + "." + t.name]
    chain = {e["name"] for tr in traces["traces"].values() for e in tr["gates"]["chain"]}
    return a, cells, dict(totals), order, far, rings, paths, chain


def check(g, a, totals, order, far, rings, paths):
    under = {k: a["under"][k] for k in TOTALS}
    if under != TOTALS:
        raise ValueError(f"T55: under the theorems are {under}, TOTALS says {TOTALS}")
    if a["depth"] != DEPTH or (rings.index(max(rings)), max(rings)) != PEAK:
        raise ValueError(f"T55: the farthest ring is {a['depth']} and the fullest {rings.index(max(rings))} with "
                         f"{max(rings)}; DEPTH and PEAK say {DEPTH}, {PEAK}")
    if {s: totals[s] for s in order} != SECTORS or order != list(SECTORS):
        raise ValueError(f"T55: the sectors, in order, are { {s: totals[s] for s in order} }, SECTORS says {SECTORS}")
    if far != FARTHEST:
        raise ValueError(f"T55: the sectors reach {far}, FARTHEST says {FARTHEST}")
    if len(a["marks"]) != N_MARKS:
        raise ValueError(f"T55: {len(a['marks'])} names are marked, N_MARKS says {N_MARKS}")
    top = max(a["nearest"].items(), key=lambda kv: (kv[1]["nearest_of"], kv[0]))
    if (top[0], top[1]["nearest_of"]) != NEAREST:
        raise ValueError(f"T55: the theorem nearest to the most is {top[0]} ({top[1]['nearest_of']}), NEAREST "
                         f"says {NEAREST}")
    u = gln.load_uses(g)
    if u["union"]["project"] != a["under"]["project"]:
        raise ValueError(f"T55: lean-uses.json counts {u['union']['project']} declarations of the project under "
                         f"the theorems, lean-depth.json {a['under']['project']}")
    for t, seq in paths.items():
        if seq[0] != f"{gln.NS}.{t}" or a["marks"][seq[0]]["distance"] != 0:
            raise ValueError(f"T55: the path of {t} does not start at the theorem")


def build():
    g = gln.load()
    a, cells, totals, order, far, rings, paths, chain = read(g)
    check(g, a, totals, order, far, rings, paths)
    M, D = a["marks"], a["depth"]

    def sec(name):
        s = M[name]["sector"]
        return "not placed" if s in ("several", "unplaced") else s

    c = Canvas(ID, f"Depth as geometry: the {num(a['under']['all'])} declarations under the {len(g.theorems)} "
               "theorems on one wheel, rings by distance from them, sectors by directory",
               f"The {len(g.theorems)} theorems of `{gln.NS}` sit at the centre. A declaration's **ring** is the "
               "least number of references from any of them to it: 1 for what a theorem's statement or proof term "
               "mentions, 2 for what those mention, and so on, as the export gives references (`T1`). Its "
               "**sector** is the top-level directory of its file, with one sector for the library (Mathlib, "
               "Batteries, Lean) and one for what no rule places in a file. There are too many declarations to "
               "draw: a **cell** is shaded by how many it holds and says how many. The **dots** are the "
               f"{N_MARKS - len(g.theorems)} declarations the trace posters name, each theorem's route to its "
               "first gate and its chain of gates, and the **lines** trace each theorem's route and chain "
               "through the rings (`T2` to `T30` draw them one at a time, `T31` side by side). No other "
               "reference is drawn: there are 248 million. The wheel is the one frame where everything under "
               "the theorems is on one page: how far down each directory lies, and where the proof is wide. "
               + gln.NOT_BUILT,
               W, "`diagrams/src/lean-depth.json`, written by `tools/lean-deps/depth.py` from the solution export "
               f"of [[@{g.page['url']}|Andrew Sutherland's page]] and the names `{gln.REPO}` declares at "
               f"{gln.short(g.commit)}; the routes and chains are `diagrams/src/lean-traces.json`'s. The export is "
               "read, not checked: which constants a term mentions. The sectors' widths and order are the "
               "diagram's own.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}; the export of the library at "
               f"{gln.short(g.checked)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- geometry: the sectors' angles
    by_cell = collections.defaultdict(list)
    for name in sorted(M, key=lambda n: (M[n]["distance"], n)):
        if M[name]["distance"]:
            by_cell[(M[name]["distance"], sec(name))].append(name)

    # A cell's count is set at the middle of its arc, so its dots stand to either side: in the outer SIDE of the
    # sector's angle at each edge, alternately left and right, and in two rows.
    def rdot(d, k=0):
        return R0 + (d - 1) * DR + (0.78 if (k // 2) % 2 == 0 else 0.34) * DR

    need = {s: max([MIN] + [(math.ceil(len(v) / 4) + 1) * PITCH / rdot(d) / SIDE for (d, ss), v in by_cell.items()
                            if ss == s]) for s in order}
    scale = (2 * math.pi - GAP) / sum(need.values())
    if scale < 1:
        raise ValueError("T55: the dots do not fit the circle at this PITCH; widen the rings")
    start, width, th = {}, {}, -math.pi / 2 + GAP / 2
    for s in order:
        start[s], width[s] = th, need[s] * scale
        th += width[s]
    ROUT = R0 + D * DR
    RL = ROUT + 62                                       # the wheel's box, labels included
    y += c.heading(X0, y, "1. The wheel")
    y += c.legend(X0, y, [("box", "blue", "a directory of the project: the darker, the more declarations"),
                          ("box", "grey", "the library"), ("box", "brown", "the project's, placed in no file"),
                          ("line", "violet", "a theorem's route and chain; the wider, the more theorems share it")],
                  title="Legend") + 16
    cx, cy = X0 + RL, y + RL
    top_count = max(max(r.values()) for r in cells[1:])
    out = []

    def pt(r, t):
        return cx + r * math.cos(t), cy + r * math.sin(t)

    def tangent(r, t, s, size, color, bold=False, family=lib.MONO):
        """Text centred at radius r, angle t, set along the tangent and never upside down."""
        x, yy = pt(r, t)
        rot = math.degrees(t) + (90 if math.sin(t) < 0 else -90)
        w = ' font-weight="bold"' if bold else ""
        return (f'<text transform="translate({x:.1f} {yy:.1f}) rotate({rot:.2f})" y="{size * 0.35:.1f}" '
                f'font-family="{family}" font-size="{size}"{w} text-anchor="middle" {lib.fill(color)}>'
                f'{escape(s)}</text>')

    # ---- the cells
    for d in range(1, D + 1):
        r0, r1 = R0 + (d - 1) * DR, R0 + d * DR
        for s in order:
            n = cells[d].get(s, 0)
            a0, a1 = start[s], start[s] + width[s]
            (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pt(r1, a0), pt(r1, a1), pt(r0, a1), pt(r0, a0)
            big = 1 if a1 - a0 > math.pi else 0
            path = (f'M {x0:.1f} {y0:.1f} A {r1:.1f} {r1:.1f} 0 {big} 1 {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f} '
                    f'A {r0:.1f} {r0:.1f} 0 {big} 0 {x3:.1f} {y3:.1f} Z')
            if n:
                op = 0.06 + 0.5 * math.log1p(n) / math.log1p(top_count)
                out.append(f'<path d="{path}" {lib.fill(ACCENT.get(s, "blue"))} fill-opacity="{op:.3f}" '
                           f'stroke="none"/>')
                rm, mid = r0 + 0.40 * DR, (a0 + a1) / 2
                label = num(n)
                if len(label) * NS * lib.MONO_EM + 6 <= rm * (a1 - a0):
                    out.append(tangent(rm, mid, label, NS, "ink"))
            out.append(f'<path d="{path}" {lib.sonly("line")} stroke-width="0.6"/>')
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R0}" {lib.fs("blue-t", "blue")} stroke-width="1.6"/>')
    for s in order:                                      # the sectors' edges and labels
        (xa, ya), (xb, yb) = pt(R0, start[s]), pt(ROUT + 8, start[s])
        out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" {lib.sonly("muted")} '
                   'stroke-width="1.2"/>')
        mid = start[s] + width[s] / 2
        up = math.sin(mid) < 0
        out.append(f'<a href="#{sector_id(s)}">')        # the rim's two lines open the sector's row at the right
        out.append(tangent(ROUT + (38 if up else 20), mid, s, 14, "ink", bold=True))
        out.append(tangent(ROUT + (20 if up else 38), mid, f"{num(totals[s])} · to ring {far[s]}", 12, "muted",
                           family=lib.SANS))
        out.append('</a>')
    (xa, ya), (xb, yb) = pt(R0, start[order[0]] + 2 * math.pi - GAP), pt(ROUT + 8, start[order[0]] + 2 * math.pi - GAP)
    out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" {lib.sonly("muted")} '
               'stroke-width="1.2"/>')
    for d in range(1, D + 1):                            # the ring numbers, up the open spoke
        out.append(f'<text x="{cx:.1f}" y="{cy - (R0 + (d - 0.5) * DR) + 3.4:.1f}" font-family="{lib.SANS}" '
                   f'font-size="10" text-anchor="middle" {lib.fill("muted")}>{d}</text>')
    out.append(f'<text x="{cx:.1f}" y="{cy - ROUT - 14:.1f}" font-family="{lib.SANS}" font-size="12" '
               f'text-anchor="middle" {lib.fill("faint")}>ring</text>')
    c.add("\n".join(out), cy + RL)

    # ---- the dots' places
    pos = {}
    ths = [f"{gln.NS}.{t.name}" for t in g.theorems]
    ang = {}
    for (d, s), names in by_cell.items():
        slots = math.ceil(len(names) / 4)
        for k, name in enumerate(names):
            off = width[s] * SIDE * (k // 4 + 1) / (slots + 1)
            ang[name] = start[s] + off if k % 2 == 0 else start[s] + width[s] - off
            pos[name] = pt(rdot(d, k), ang[name])
    # A theorem's dot stands in the centre disc towards the first declaration of its path, the dots kept apart.
    want = sorted((next((ang[n] for n in paths[t.name] if n in ang), -math.pi / 2), f"{gln.NS}.{t.name}")
                  for t in g.theorems)
    sep, got = 1.6 * PITCH / (R0 * 0.80), []
    for th0, name in want:
        got.append(max(th0, got[-1] + sep) if got else th0)
    shift = sum(b - a for (a, _), b in zip(want, got)) / len(got)
    for (_, name), th1 in zip(want, got):
        pos[name] = pt(R0 * 0.80, th1 - shift)
    edges = collections.Counter()
    for seq in paths.values():
        edges.update(zip(seq, seq[1:]))
    lines = []
    for (p, q), n in sorted(edges.items()):
        (xa, ya), (xb, yb) = pos[p], pos[q]
        lines.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" {lib.sonly("violet")} '
                     f'stroke-width="{1.1 + 3.4 * (n - 1) / (len(ths) - 1):.2f}" stroke-opacity="0.8" '
                     'stroke-linecap="round"/>')
    c.add("\n".join(lines))
    number = {}
    for name in sorted(pos, key=lambda n: (M[n]["distance"], order.index(sec(n)), n)):
        number[name] = len(number) + 1
    for name, k in number.items():
        x, yy = pos[name]
        acc = "blue" if M[name]["distance"] == 0 else ("violet" if name in chain else "teal")
        c.add(f'<g id="d{k}">')
        c.add(lib.halo(x - 5, yy - 5, 10, 10, acc, pad=6, rx=11))
        c.anchors.append(f"d{k}")
        c.add(f'<a href="#r{k}"><circle cx="{x:.1f}" cy="{yy:.1f}" r="{4.4 if name in chain else 3.6}" '
              f'{lib.fs(acc, "bg")} stroke-width="1.2"><title>{k}. {escape(name)} · ring {M[name]["distance"]}'
              '</title></circle></a>')
        c.add('</g>')
    c.text(cx, cy + 5, f"{len(ths)} theorems", 13, "blue", anchor="middle", bold=True)
    c.blocks.append((cx - RL, cy - RL, cx + RL, cy + RL, "wheel"))

    # ---- right of the wheel
    XR = X0 + 2 * RL + G
    RW = c.x1 - XR
    yr = y
    peak_d, peak_n = PEAK
    yr += c.card(XR, yr, RW, "How to read it", [
        f"**Ring {peak_d} is the fullest**, with {num(peak_n)} declarations; half of everything lies within ring "
        f"{next(d for d in range(D + 1) if 2 * sum(rings[:d + 1]) >= sum(rings))}. The farthest declaration is "
        f"{D} references from the nearest theorem.",
        "A cell's shade is the logarithm of its count, so a cell ten times fuller is one step darker, not ten. "
        "The sectors are ordered by how far out their declarations lie on average, clockwise from the top; "
        "their widths are equal unless dots need room.",
        f"A dot is violet if it is a gate of some theorem's chain, teal if it is only on a route, blue for a "
        "theorem (in the centre disc, towards where its path goes). A dot opens its row in the table below, "
        "and the row's number opens the dot; the dot's own tooltip names it. A sector's name on the rim opens "
        "its row in the table of sectors.",
        "A ring here is the distance from the **nearest** theorem, so it can be less than the distance `T2` to "
        "`T30` give from one theorem.",
        f"{num(a['under']['not_under'])} declarations of the export are under no theorem of `{gln.NS}`: the "
        "export also holds what the other names of `comparator.json` depend on.",
    ], accent="amber", size=13.5) + G
    yr += c.heading(XR, yr, "Declarations by ring")
    bw = RW - 60 - 90
    row = 15
    for d in range(D + 1):
        yy = yr + d * row
        lib_n = cells[d].get("library", 0)
        c.text(XR + 22, yy + 11, str(d), 10.5, "muted", anchor="end")
        gln.bar(c, XR + 32, yy + 2, bw * rings[d] / peak_n, 10, [(rings[d] - lib_n, "blue"), (lib_n, "grey")])
        c.text(XR + 38 + bw * rings[d] / peak_n, yy + 11, num(rings[d]), 10.5, "muted")
    yr += (D + 1) * row + 8
    yr += c.legend(XR, yr, [("box", "blue", "the project's"), ("box", "grey", "the library's")]) + G
    cols = [("Sector", 230), ("Declarations", 120), ("Fullest ring", 100), ("Farthest", 0)]
    cols[-1] = ("Farthest", RW - sum(w for _, w in cols))
    rows = []
    for s in order:
        full = max(range(D + 1), key=lambda d: (cells[d].get(s, 0), -d))
        label = f"[[@{gln.TREE}{s}|`{s}`]]" if s in g.tree["areas"] else s
        rows.append({"cells": [label, num(totals[s]), str(full), str(far[s])], "accent": ACCENT.get(s, "blue"),
                     "anchor": sector_id(s)})
    yr += c.table(XR, yr, cols, rows) + G

    # ---- below: the dots, and the theorems
    y = max(cy + RL, yr) + 30
    y += c.heading(X0, y, f"2. The {len(number)} dots: the theorems, their routes and their chains of gates")
    y += c.para(X0, y, WW, "A row is a dot, by ring and then by sector. The number opens the dot on the wheel, and "
                "the dot opens its row. "
                "**On** counts the theorems whose route or chain passes through it. A gate is a declaration every "
                "chain of references from a theorem to what it gates must pass through (`T2`).", 13.5, "muted") + 14
    on = collections.Counter()
    for seq in paths.values():
        on.update(set(seq))
    per = math.ceil(len(number) / 3)
    tw = (WW - 2 * G) / 3
    cols = [("Dot", 62), ("Declaration", 0), ("Ring", 62), ("Sector", 190), ("On", 56)]
    cols[1] = ("Declaration", tw - sum(w for _, w in cols))
    names = list(number)
    hmax = 0
    for j in range(3):
        rows = []
        for name in names[j * per:(j + 1) * per]:
            k, m = number[name], M[name]
            acc = "blue" if m["distance"] == 0 else ("violet" if name in chain else "teal")
            shown = gln.fit(name, cols[1][1] - 20, 13)
            where = m["where"] if m["where"] and "/" in m["where"] else None
            label = (f"[[@{gln.url(where)}|`{shown}`]]" if where and m["distance"] else f"`{shown}`")
            rows.append({"cells": [f"[[@#d{k}|{k}]]", label, str(m["distance"]), sec(name), str(on[name])],
                         "accent": acc, "anchor": f"r{k}"})
        hmax = max(hmax, c.table(X0 + j * (tw + G), y, cols, rows, size=13))
    y += hmax + 40
    y += c.heading(X0, y, "3. Which theorem is nearest")
    y += c.para(X0, y, WW, "A row is a theorem. **Under it** is every declaration it depends on (the trace "
                "posters' count). **Nearest of** counts the declarations for which no other theorem is nearer, "
                "ties counted for each: it is large for a theorem that reaches the bulk of the library by a short "
                "route, and says nothing about which theorem is harder.", 13.5, "muted") + 14
    order_t = sorted(a["nearest"], key=lambda k: (-a["nearest"][k]["nearest_of"], k))
    per = math.ceil(len(order_t) / 2)
    tw = (WW - G) / 2
    cols = [("Theorem", 0), ("Under it", 130), ("Nearest of", 130), ("Share of what is under it", 200),
            ("Its farthest", 110), ("Farthest it is nearest of", 190)]
    cols[0] = ("Theorem", tw - sum(w for _, w in cols))
    hmax = 0
    for j in range(2):
        rows = []
        for k in order_t[j * per:(j + 1) * per]:
            v = a["nearest"][k]
            rows.append([f"`{k}`", num(v["under"]), num(v["nearest_of"]),
                         f"{100 * v['nearest_of'] / v['under']:.0f}%", f"ring {v['farthest']}",
                         f"ring {v['farthest_nearest']}"])
        hmax = max(hmax, c.table(X0 + j * (tw + G), y, cols, rows, size=13))
    y += hmax
    c.ymax = max(c.ymax, y)
    return c
