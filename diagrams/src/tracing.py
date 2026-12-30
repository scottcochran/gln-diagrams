"""The trace posters (T2 and after): one theorem of `Results` followed down through what lies under it.

`tools/lean-deps/trace.py` follows each theorem through the solution export: what its statement and proof mention,
how far below it each declaration is, which declarations are gates (everything below a gate is reached only
through it), and which files hold what lies under it. Each theorem has a module `d_t<n>_trace_<theorem>.py` that
records what its trace says and calls `build` here, which compares, in both directions, and draws: the route from
the theorem to its largest gate, the chain of gates below, the levels, the directories, and the first gate under
every theorem. The build fails if the route, a gate, a count, a level or a directory differs from what the module
records, or if what lies under a theorem differs from what T1 draws."""
import gln
import lib
from gln import num
from lib import Canvas

W = 3000
G = 32
MAX_ROWS = 36           # of the first table; the rest are counted in its note
KIND = {"thm": "theorem", "def": "definition", "inductive": "inductive type", "ctor": "constructor",
        "recursor": "recursor", "opaque": "opaque", "axiom": "axiom", "quot": "quotient"}


def ids(g):
    """The poster of each theorem's trace: T2 is ramanujan_selberg's, the first drawn; the others follow in
    comparator.json's order."""
    rest = [t.name for t in g.theorems if t.name != "ramanujan_selberg"]
    return {"ramanujan_selberg": "T2", **{t: f"T{i + 3}" for i, t in enumerate(rest)}}


def count(k, word):
    return f"{num(k)} {word}" + ("" if k == 1 else "s")


def slug(theorem):
    return "trace-" + theorem.replace("_", "-")


def short_path(f, tail=2):
    """A file as its directory, an ellipsis and its last `tail` parts."""
    parts = f.split("/")
    return f if len(parts) <= tail + 1 else "/".join([parts[0], "…", *parts[-tail:]])


def where(card, maxw=None, size=12.5):
    """Where a declaration is: its file, linked, shortened until it fits maxw."""
    if not card.get("project", True):
        return "the library's"
    f = card.get("where")
    if not f or f in ("several", "unplaced"):
        return {"several": "several files", "unplaced": "not placed"}.get(f, "")
    label = short_path(f, 2)
    if maxw and lib.width(label, size, "m") > maxw:
        label = gln.fit(short_path(f, 1), maxw, size)
    return gln.at(f, text=label)


def read(tr):
    lv = [x["project"] + x["library"] for x in tr["levels"]]
    wide = max(range(len(lv)), key=lambda i: lv[i])
    levels = {"deepest": len(lv) - 1, "widest": wide, "widest_count": lv[wide],
              "tree_depth": tr["gates"]["tree_depth"], "no_gate": tr["gates"]["nearest_gate_is_the_theorem"]}
    d = tr["direct"]
    thms = [r for r in d["proof"]["project"] if r["kind"] == "thm"]
    cited = (len(thms), sum(1 for r in thms if 10 * r["under"] > 9 * tr["under"]["all"]))
    return lv, levels, cited


def first_gates(all_):
    first = {}
    for t, v in all_["first_gate"].items():
        first.setdefault(v["name"], []).append(t)
    return first


def common(g, u, all_):
    """The first gate most theorems share, the theorems it is the first gate of, and those whose first gate is a
    theorem of Results that has it. Checked against T1: together they are the theorems on the common body."""
    first = first_gates(all_)
    gate = max(first, key=lambda k: (len(first[k]), k))
    extra = [t for t, v in all_["first_gate"].items()
             if v["name"].startswith(gln.NS + ".") and v["name"][len(gln.NS) + 1:] in first[gate]]
    big = [t["name"] for t in u["theorems"] if t["closure"]["project"] > 1_000_000]
    if sorted(first[gate] + extra) != sorted(big):
        raise ValueError(f"traces: the theorems whose first gate is {gate} (or a theorem that has it) are no longer "
                         "the theorems T1 finds on the common body; re-read the note under the last table")
    t1 = {t["name"]: t["closure"] for t in u["theorems"]}
    if set(t1) != set(all_["first_gate"]) or any(t1[t]["all"] != v["under"] for t, v in all_["first_gate"].items()) \
            or set(all_["traces"]) != {t.name for t in g.theorems}:
        raise ValueError("traces: what lies under a theorem differs between lean-traces.json and lean-uses.json "
                         "(T1): rebuild both from one run of tools/lean-deps")
    return first, gate, extra


def check(ident, theorem, E, g, u, all_, tr, lv, levels, cited):
    T = f"{ident} ({theorem})"
    if ids(g).get(theorem) != ident:
        raise ValueError(f"{T}: the poster of this theorem's trace is {ids(g).get(theorem)}")
    if tr["under"] != E["UNDER"]:
        raise ValueError(f"{T}: {tr['under']} lie under it, UNDER says {E['UNDER']}")
    t1 = next(t["closure"] for t in u["theorems"] if t["name"] == theorem)
    if (t1["project"], t1["library"]) != (E["UNDER"]["project"], E["UNDER"]["library"]):
        raise ValueError(f"{T}: what lies under it differs from T1's file")
    d = tr["direct"]
    direct = {k: (len(d[k]["project"]), d[k]["library"]) for k in ("statement", "proof")}
    if direct != E["DIRECT"] or cited != E["CITED"]:
        raise ValueError(f"{T}: its own references are {direct}, of which theorems {cited}; DIRECT and CITED say "
                         f"{E['DIRECT']}, {E['CITED']}")
    route = [r["name"] for r in tr["route"]]
    chain = [(c["name"], c["gates"]) for c in tr["gates"]["chain"]]
    gates = [(c["name"], c["gates"]) for c in tr["gates"]["largest"]]
    if route != E["ROUTE"] or chain != E["CHAIN"] or gates != E["GATES"]:
        raise ValueError(f"{T}: the route is {route}, the chain {chain}, the largest gates {gates}; ROUTE, CHAIN and "
                         f"GATES say {E['ROUTE']}, {E['CHAIN']}, {E['GATES']}")
    if chain and (route[0] != gln.NS + "." + theorem or route[-1] != chain[0][0] or gates[0] != chain[0]
                  or len(route) - 1 != tr["gates"]["chain"][0]["distance"]):
        raise ValueError(f"{T}: the route does not run from the theorem to the largest gate by a shortest way")
    if bool(chain) != bool(route):
        raise ValueError(f"{T}: a route without a chain, or a chain without a route")
    if levels != E["LEVELS"] or sum(lv) != E["UNDER"]["all"]:
        raise ValueError(f"{T}: the levels give {levels} and {sum(lv)} declarations; LEVELS says {E['LEVELS']}")
    lo, hi, pct = E["MIDDLE"]
    if 100 * sum(lv[lo:hi + 1]) // sum(lv) != pct:
        raise ValueError(f"{T}: {100 * sum(lv[lo:hi + 1]) // sum(lv)}% of the declarations lie {lo} to {hi} "
                         f"references down, MIDDLE says {pct}")
    dirs = tr["where"]["directories"]
    if dirs != E["DIRECTORIES"] or sum(dirs.values()) != E["UNDER"]["project"]:
        raise ValueError(f"{T}: the directories are {dirs}, DIRECTORIES says {E['DIRECTORIES']}")
    if set(dirs) - {"several", "unplaced"} - set(g.tree["areas"]):
        raise ValueError(f"{T}: a declaration is placed in a directory the checkout does not have")
    pc = all_["placement_check"]
    if "PLACED" in E and (pc["private_tested"], pc["in_their_module"]) != E["PLACED"]:
        raise ValueError(f"{T}: the placement check gives {pc}, PLACED says {E['PLACED']}")
    if "FIRST_GATE" in E and first_gates(all_) != E["FIRST_GATE"]:
        raise ValueError(f"{T}: the first gates are {first_gates(all_)}, FIRST_GATE says {E['FIRST_GATE']}")


def build(ident, theorem, E):
    """The trace poster `ident` of `theorem`; E holds what the poster's module records."""
    g = gln.load()
    u = gln.load_uses(g)
    all_ = gln.load_traces(g)
    tr = all_["traces"][theorem]
    lv, levels, cited = read(tr)
    check(ident, theorem, E, g, u, all_, tr, lv, levels, cited)
    first, common_gate, extra = common(g, u, all_)
    ID = ids(g)
    ex, un = all_["export"], tr["under"]
    chain, route = tr["gates"]["chain"], tr["route"]
    DIRECT, LEVELS, MIDDLE = E["DIRECT"], E["LEVELS"], E["MIDDLE"]
    composite = next(t for t in g.theorems if t.name == theorem).composite
    c = Canvas(ident, f"One proof traced: `{theorem}`, down through the {num(un['all'])} declarations under it",
               f"Read from the solution export of [[@{g.page['url']}|Andrew Sutherland's page]], as T1 is. A "
               "declaration **refers** to each constant its statement or proof mentions. A declaration is a "
               "**gate** for another when every chain of references from the theorem to the other passes through "
               "it. **Left**: what the theorem itself mentions. **Right**: a shortest route of references from the "
               "theorem to its largest gate, then the chain of gates below. **Below**: how far down the "
               "declarations are, where their files are, and the first gate under each theorem of `Results`. "
               "**This reads which constants the terms mention; it is not a kernel, checks no proof, and a term "
               "can mention what it does not need.** " + gln.NOT_BUILT,
               W, f"`diagrams/src/lean-traces.json`, written by `tools/lean-deps/trace.py` from the export (sha256 "
               f"`{ex['sha256']['compressed'][:16]}…` compressed, as the page states) of `{gln.REPO}` at "
               f"{gln.short(ex['library_commit'])}; the files that declare each name, {gln.LEXICAL}, at "
               f"{gln.short(all_['declared_at'])}.",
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
    in_proof = {r["name"] for r in d["proof"]["project"]}
    refs = d["proof"]["project"] + [r for r in d["statement"]["project"] if r["name"] not in in_proof]
    refs.sort(key=lambda r: (-r["under"], r["name"]))
    rows = []
    for r in refs[:MAX_ROWS]:
        mark = " · stated only" if r["name"] not in in_proof else " · stated" if r["name"] in in_statement else ""
        rows.append({"cells": [gln.fit(r["name"], 560, 12.5), KIND[r["kind"]] + mark, where(r, 428), num(r["under"])],
                     "accent": "blue" if r["kind"] == "thm" else "grey"})
    yl = y
    if rows:
        th = c.table(X0, y, [("Mentioned by the proof" if not (in_statement - in_proof) else "Mentioned", 590,
                              {"mono": True}), ("Kind", 190), ("Declared in", 450),
                             ("Under it", LW - 1230, {"align": "right"})], rows, size=12.5)
        yl = y + th + 12
    note = (f"**stated**: the statement mentions it too ({DIRECT['statement'][0]} of the project's, and "
            f"{DIRECT['statement'][1]} of the library's). **Under it**: the declarations reached from it, of "
            f"{num(un['all'])} under the theorem. ")
    if in_statement - in_proof:
        note += "**stated only**: the statement mentions it and the proof does not. "
    if len(refs) > MAX_ROWS:
        note += (f"The {MAX_ROWS} with the most under them are drawn; the other {len(refs) - MAX_ROWS} each have "
                 f"at most {num(refs[MAX_ROWS]['under'])}. ")
    note += (f"The proof cites {cited[0]} of the project's theorems"
             + (f" ({cited[1]} with more than nine tenths of everything under the theorem beneath it)."
                if cited[0] else "."))
    yl += c.para(X0, yl + 14, LW, note, 12.5, "muted") + 20

    # ---- band 1 right: the route, then the chain of gates
    title = (f"2. The route to the largest gate ({count(len(route) - 1, 'reference')}), and the "
             f"{count(len(chain), 'gate')} below"
             if chain else "2. The theorem: no gate under it stands before as many as "
             f"{all_['chain_min']} declarations")
    y = y0 + c.heading(XR, y0, title)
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
    gln.anchored(c, ident, XR, yy, RW, ch, "green", name=theorem)
    here = next(t for t in g.theorems if t.name == theorem)
    node(yy, gln.NS + "." + theorem, "the theorem · " + gln.at(here.file, text=here.file), "green")
    c.add("</g>")
    yy += ch + gap
    for r in route[1:-1]:
        c.arrow([(XR + 60, yy - gap), (XR + 60, yy)], "grey", label="refers to", lsize=11, loff=(52, 0))
        node(yy, r["name"], f"{KIND[r['kind']]} · refers to the next · " + where(r), "grey")
        yy += ch + gap
    for i, k in enumerate(chain):
        c.arrow([(XR + 60, yy - gap), (XR + 60, yy)], "grey" if i == 0 else "amber",
                label="refers to" if i == 0 else "its largest gate", lsize=11, loff=(52 if i == 0 else 68, 0))
        nxt = ", ".join(num(x) for x in k["next"])
        node(yy, k["name"], f"{KIND[k['kind']]} · {k['distance']} below the theorem · " + where(k), "amber",
             frac=k["gates"] / un["all"],
             count=f"gates {num(k['gates'])}" + (f" · the next largest beside it: {nxt}" if nxt else ""))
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
    c.blocks.append((X0, y, X0 + CW, y + CH + 24, "chart levels"))
    c.legend(X0, y + CH + 34, [("box", "blue", "the project's"), ("box", "grey", "the library's")],
             title="Declarations at that distance", maxw=CW)
    XC = X0 + CW + G
    body = [
        f"The proof mentions {count(DIRECT['proof'][0] + DIRECT['proof'][1], 'declaration')}. Following references, the "
        f"rest lie up to **{LEVELS['deepest']} references** below; {MIDDLE[2]}% are {MIDDLE[0]} to {MIDDLE[1]} "
        f"below, and the most, {num(LEVELS['widest_count'])}, are {LEVELS['widest']} below.",
        f"**{num(LEVELS['no_gate'])}** declarations have no gate but the theorem: it mentions them, or more than "
        "one way leads to each."
        + (f" The largest gate, `{chain[0]['name']}`, stands before {num(chain[0]['gates'])}, "
           f"{100 * chain[0]['gates'] // un['all']}% of everything under the theorem; gates nest "
           f"{LEVELS['tree_depth']} deep." if chain else f" Gates nest {LEVELS['tree_depth']} deep."),
        "That a gate is where a part of the proof is concentrated is this poster's reading. A gate is a fact "
        "about which constants terms mention: it does not say the theorem needs what is behind it, and it is "
        "not a step of the mathematical argument.",
    ]
    if composite:
        body.insert(0, "This theorem restates others (R1): its proof is the theorems it restates, put together, "
                    "and what lies under it is what lies under them.")
    hc = c.card(XC, y, WW - CW - G, "What the levels and the gates say", body, accent="amber", size=13.5)
    y += max(CH + 70, hc) + 26

    # ---- band 3: where, the largest gates, the first gate under every theorem
    third = (WW - 2 * G) / 3
    ya = y
    ha = c.heading(X0, ya, "4. Where what lies under it is declared")
    dirs = sorted(((v, k) for k, v in E["DIRECTORIES"].items()), key=lambda e: (-e[0], e[1]))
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
    absent = sorted(set(g.tree["areas"]) - set(E["DIRECTORIES"]))
    pc = all_["placement_check"]
    yy += c.para(X0, yy + 14, third, f"The project's {num(un['project'])} declarations under the theorem, in "
                 f"{num(tr['where']['files'])} files. "
                 + ("Nothing under it is in " + ", ".join(f"`{a}`" for a in absent) + ". " if absent else
                    "Every directory holds some of it. ")
                 + f"A declaration's file is found from its name: of {num(pc['private_tested'])} private "
                 "declarations in the export, whose names carry their module, the rule places "
                 f"{num(pc['in_their_module'])} in that module.", 12.5, "muted") + 14
    y1 = yy

    X2 = X0 + third + G
    hb = c.heading(X2, ya, "5. The largest gates right under the theorem")
    rows = [{"cells": [gln.fit(k["name"], 410, 12), where(k, third - 552, 12), num(k["gates"])],
             "accent": "amber" if chain and k["name"] == chain[0]["name"] else None}
            for k in tr["gates"]["largest"]]
    th = c.table(X2, ya + hb, [("Gate", 430, {"mono": True}), ("Declared in", third - 530),
                               ("Gates", 100, {"align": "right"})], rows, size=12)
    y2 = ya + hb + th + 12
    y2 += c.para(X2, y2 + 14, third, "Each has the theorem as its nearest gate: no other declaration stands "
                 "before it." + (" The first is the head of the chain above." if chain else ""), 12.5,
                 "muted") + 14

    X3 = X2 + third + G
    hd = c.heading(X3, ya, "6. The first gate under each theorem of `Results`, and its trace")
    mine = all_["first_gate"][theorem]["name"]
    rows = []
    for gate, ts in sorted(first.items(), key=lambda e: (-len(e[1]), e[0])):
        who = " ".join(f"`{ID[t]}`" for t in sorted(ts, key=lambda t: int(ID[t][1:]))) if len(ts) > 1 else f"`{ID[ts[0]]}` `{ts[0]}`"
        rows.append({"cells": [gln.fit(gate, 400, 12), who], "accent": "amber" if gate == mine else None})
    th = c.table(X3, ya + hd, [("Largest gate right under it", 420, {"mono": True}),
                               ("The traces of the theorems it is under", third - 420)], rows, size=12)
    y3 = ya + hd + th + 12
    same = [v["gates"] for v in all_["first_gate"].values() if v["name"] == common_gate]
    y3 += c.para(X3, y3 + 14, third, f"This poster is `{ident}`. `{common_gate}` is the first gate under "
                 f"{len(first[common_gate])} of the {len(all_['first_gate'])} theorems, gating between "
                 f"{num(min(same))} and {num(max(same))} declarations under each. With "
                 + ", ".join(f"`{t}`" for t in extra) + ", whose first gate is a theorem of `Results` that has it, "
                 f"these are the {len(first[common_gate]) + len(extra)} theorems T1 finds on one common body.",
                 12.5, "muted") + 14
    c.ymax = max(c.ymax, y1, y2, y3)
    return c
