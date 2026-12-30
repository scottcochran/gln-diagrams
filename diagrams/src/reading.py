"""The definitions read: what the seven posters T36 to T42 share.

Each poster takes one first gate and quotes, in full, every declaration of the project needed to state it that a
file declares under its own name, in the order of T35's outline; then says what the library's part is made of.
A module records what `lean-gates.json` and the files say for its gate; `build` compares both ways, then draws."""
import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

W = 3000
G = 32
QUOTE_MAX = 60          # at most this many lines of a declaration are quoted
N_ROOTS = 12            # the library's part is drawn by this many first parts of names, and the rest together


def slug(gate):
    return "read-" + gate.split(".")[-1].replace("_", "-")


def read(g, A, GA, gate):
    at, before = gating.where(A)
    rows = GA["gates"][gate]["tree"]
    d = gln.read_decl(at[gate], gate)
    kids = {}
    for r in rows:
        kids.setdefault(r["from"], []).append(r)
    order = []

    def walk(name):
        for r in sorted(kids.get(name, []), key=lambda r: (-r["needs"], r["name"])):
            order.append(r)
            walk(r["name"])
    walk(gate)
    blocks = [(r, gln.read_block(r["where"], r["name"])) for r in order
              if r["where"] not in ("several", "unplaced") and gln.declares(r["where"], r["name"])]
    theorems = [t for t, tr in A["traces"].items()
                if [c["name"] for c in tr["gates"]["chain"] if not c["name"].startswith(gln.NS + ".")][0] == gate]
    return d, order, blocks, theorems, before[gate]


def facts(GA, gate, order, blocks):
    s, L = GA["gates"][gate]["to_state"], GA["gates"][gate]["library"]
    roots = sorted(L["by_root"].items(), key=lambda e: (-e[1], e[0]))
    return {
        "UNDER": (s["project"], s["library"], s["depth"]),
        "PLACED": (len(blocks), len(order)),
        "STATEMENTS": {r["name"]: (b.path, b.line, len(b.lines), gating.digest(b.lines)) for r, b in blocks},
        "TOPS": [(k, v) for k, v in roots[:N_ROOTS]],
        "CITED": (L["direct"], [(m["name"], m["users"]) for m in L["most_used"][:3]]),
    }


def check(ident, gate, E, GA, order, blocks):
    got = facts(GA, gate, order, blocks)
    if set(E) != set(got):
        raise ValueError(f"{ident}: the module records {sorted(E)}, the poster checks {sorted(got)}")
    for k in got:
        if got[k] != E[k] or (isinstance(got[k], dict) and list(got[k]) != list(E[k])):
            if isinstance(got[k], dict):
                diff = [n for n in list(got[k]) + [x for x in E[k] if x not in got[k]]
                        if got[k].get(n) != E[k].get(n)] or "their order"
                raise ValueError(f"{ident}: under {gate}, {diff} are now "
                                 f"{[got[k].get(n) for n in diff] if isinstance(diff, list) else ''}; {k} says "
                                 f"{[E[k].get(n) for n in diff] if isinstance(diff, list) else ''}: re-read what "
                                 "the poster quotes")
            raise ValueError(f"{ident}: under {gate}, the sources give {got[k]}, {k} says {E[k]}")
    if len(order) != GA["gates"][gate]["to_state"]["project"]:
        raise ValueError(f"{ident}: the outline of {gate} does not hang together")
    if any(len(b.lines) > QUOTE_MAX for _, b in blocks):
        raise ValueError(f"{ident}: a declaration is longer than {QUOTE_MAX} lines; the poster says each is "
                         "quoted in full")


def build(ident, gate, E):
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    d, order, blocks, theorems, rng = read(g, A, GA, gate)
    check(ident, gate, E, GA, order, blocks)
    IDS = tracing.ids(g)
    s, L = GA["gates"][gate]["to_state"], GA["gates"][gate]["library"]
    n_lines = sum(len(b.lines) for _, b in blocks)
    last = gate.split(".")[-1]
    c = Canvas(ident, f"The definitions read: the {num(len(blocks))} declarations `{last}` is stated in, as their "
               "files have them",
               f"`T35` names every declaration of the project it takes to state the gate `{gate}` and quotes none. "
               f"Here each one a file declares under its own name is quoted in full, {num(n_lines)} lines in all, "
               "in the order of that outline: a declaration comes after the one it hangs under, and the step is "
               "how many references it is from the gate. **Band 3** says what the library's part of the statement "
               "is made of. **This is the text to read, not a reading of it: no card says what a definition "
               "means, and variables and notation in force are not part of what is quoted.** " + gln.NOT_BUILT,
               W, "Which declarations, in which order, and the library's part: `diagrams/src/lean-gates.json`, "
               "read from the export by `tools/lean-deps/gates.py`. Their text: the files of "
               f"`{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S, LEAD = 12.5, 19

    # ---- band 1: the gate
    y += c.heading(X0, y, "1. The gate")
    who = " ".join(f"`{IDS[t]}`" for t in theorems[:8]) + (f" and {len(theorems) - 8} more"
                                                           if len(theorems) > 8 else "")
    y += c.para(X0, y, WW, f"`{gate}` is the first gate under {len(theorems)} "
                + ("theorem" if len(theorems) == 1 else "theorems") + f" ({who}) and stands before "
                f"{gating.stands_before(rng)} declarations. " + gating.to_state(s), 13.5, "muted") + 8
    gating.well(c, X0, y, WW, len(d.statement))
    gating.quote(c, X0 + 12, y + 16, d.path, d.line, d.statement, WW - 24)
    y += len(d.statement) * LEAD + 8 + 34

    # ---- band 2: the declarations
    y += c.heading(X0, y, f"2. The {num(len(blocks))} declarations, in the outline's order")
    rest = len(order) - len(blocks)
    if rest:
        y += c.para(X0, y, WW, f"{num(rest)} more declarations of the project are needed to state the gate and "
                    "are not declared in a file under their own name by the text rule; `T35` lists them in grey.",
                    13, "muted") + 10
    cw = (WW - G) / 2
    heights = [22 + len(b.lines) * LEAD + 8 + 16 for _, b in blocks]
    half = sum(heights) / 2
    acc, split = 0, len(blocks)
    for i, h in enumerate(heights):
        if acc + h / 2 > half:
            split = i
            break
        acc += h
    ys = [y, y]
    for i, (r, b) in enumerate(blocks):
        k = 0 if i < split else 1
        x, yy = X0 + k * (cw + G), ys[k]
        head = [(gln.fit(r["name"], cw - 520, 13), "mb", "@" + gln.url(b.path, b.line))]
        c.add(lib.render_line(x, yy + 14, head, 13, "ink"))
        c.text(x + cw, yy + 14, f"step {r['step']} · needs {num(r['needs'])} · {b.path.split('/')[-1]}:{b.line}",
               11.5, "muted", anchor="end")
        gating.well(c, x, yy + 22, cw, len(b.lines))
        gating.quote(c, x + 12, yy + 38, b.path, b.line, b.lines, cw - 24)
        ys[k] += heights[i]
    y = max(ys) + 18

    # ---- band 3: the library's part
    y += c.heading(X0, y, f"3. The library's part: {num(L['all'])} declarations")
    roots = sorted(L["by_root"].items(), key=lambda e: (-e[1], e[0]))
    shown = roots[:N_ROOTS]
    other = L["all"] - sum(v for _, v in shown)
    top = max(shown[0][1], 1)
    c.text(X0, y + 4, f"by the first part of the name: the {len(shown)} largest of {num(len(roots))}", 12.5, "muted")
    c.text(X0 + cw + G, y + 4, f"the {len(L['most_used'])} the project's declarations refer to most, of "
           f"{num(L['direct'])} they refer to directly: by how many of them", 12.5, "muted")
    y += 22
    for i, (k, v) in enumerate(shown + [(f"the other {num(len(roots) - len(shown))}", other)]):
        ry = y + i * 24
        last_row = i == len(shown)
        c.add(lib.render_line(X0, ry + 13, [(k, "r" if last_row else "m", None)], 12.5, "muted" if last_row else "ink"))
        if not last_row:
            gln.bar(c, X0 + 330, ry + 1, 700 * v / top, 15, [(v, "grey")])
            c.text(X0 + 330 + 700 * v / top + 8, ry + 13, num(v), 12.5, "ink")
        else:
            c.text(X0 + 330, ry + 13, num(v), 12.5, "muted")
    mu = L["most_used"]
    per = (len(mu) + 1) // 2
    for i, m in enumerate(mu):
        col, row = divmod(i, per)
        x = X0 + cw + G + col * (cw / 2)
        c.add(lib.render_line(x, y + row * 24 + 13, [(gln.fit(m["name"], cw / 2 - 90, 12.5), "m", None)], 12.5,
                              "ink"))
        c.text(x + cw / 2 - 30, y + row * 24 + 13, num(m["users"]), 12.5, "muted", anchor="end")
    y += max(len(shown) + 1, per) * 24 + 30

    # ---- band 4
    y += c.heading(X0, y, "4. How to read these")
    third = (WW - 2 * G) / 3
    kinds = {}
    for _, b in blocks:
        kinds[b.kind] = kinds.get(b.kind, 0) + 1
    notes = [
        ("Quoted in full", "grey", [
            f"Each declaration is its lines of the file at the pinned commit, from its keyword through the "
            "indented lines that follow; a line too long for the column is cut and ends ` …`. Each line links to "
            "its line of the file.",
            "By keyword: " + ", ".join(f"{v} `{k}`" for k, v in sorted(kinds.items(), key=lambda e: (-e[1], e[0])))
            + ". **Needs** is how many declarations of the project it takes to state that one in turn.",
        ]),
        ("What is not here", "amber", [
            f"{num(rest)} of the {num(len(order))} declarations of the project have no line of their own in a "
            "file by the text rule." if rest else
            f"All {num(len(order))} declarations of the project are quoted.",
            "The order is one outline of the references, not the only one, and to read a definition is still to "
            "know the notation and variables of its file. The poster reads the text out; it does not interpret "
            "it.",
        ]),
        ("The library", "green", [
            f"Stating the gate takes {num(L['all'])} declarations of the library, down to step {s['depth']}; the "
            f"project's declarations refer directly to {num(L['direct'])} of them. The first part of a name is a "
            "namespace or a type; it is not a file of Mathlib, which the export does not record.",
            "These are counts of names in the export. Nothing of the library is quoted here; `T53` reads its "
            "sources and says where these declarations are.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
