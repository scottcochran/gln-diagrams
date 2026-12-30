"""F3 — The library: its fifteen directories, their size, and which imports which.

`tools/scan-tree.py` reads every Lean file of the checkout: how many files and lines each top-level directory
has, and every `import` line. This poster draws the directories by size, the matrix of imports between them, and
what the solution module reaches. The build fails if a directory's file count, the totals, the depth, the files
nothing imports, the most imported files or the largest off-diagonal imports differ from what is recorded here."""
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "F3", "library"

W = 3000
G = 32
COUNTS = {
    "AbcConjecture": 5183, "AbelianVarieties": 2470, "AlgebraicGeometry": 2747, "AnabelianGeometry": 42847,
    "ArtinConjecture": 24666, "AutomorphicForms": 7839, "ForMathlib": 767, "Functoriality": 6318,
    "GaussianModel": 26908, "Motives": 1235, "PCurvature": 659, "PadicHodgeTheory": 160, "Reciprocity": 5016,
    "Results": 1742, "ZilberPink": 939,
}
TOTALS = {"files": 129496, "lines": 18164368, "import_edges": 372423, "reached": 129496, "depth": 289}
UNREACHED = []                          # files the solution module does not reach
TOPS = ["Results.All"]                  # files no other file imports
TOP = ["ForMathlib.Compatibility.MemLp", "AlgebraicGeometry.CurvesAndAbelianSchemes.Proofs.OpenCommand",
       "AnabelianGeometry.Foundations.CurvesGoodReduction.Curves.BasicProperties"]   # the three most imported
HEAVIEST = [("Reciprocity", "Functoriality"), ("ArtinConjecture", "Functoriality"), ("ForMathlib", "ForMathlib")]
N_SELF_CONTAINED = 0                    # directories that import no other directory and are imported by none


def read(g):
    t = g.tree
    names = sorted(t["areas"], key=lambda a: (-t["areas"][a]["lines"], a))
    cross = sorted(((t["matrix"][a][b], a, b) for a in names for b in names if a != b and t["matrix"][a][b]),
                   key=lambda e: (-e[0], e[1], e[2]))
    alone = [a for a in names if not any(t["matrix"][a][b] or t["matrix"][b][a] for b in names if b != a)]
    return names, cross, alone


def check(g, names, cross, alone):
    t = g.tree
    counts = {a: t["areas"][a]["files"] for a in t["areas"]}
    if counts != COUNTS:
        raise ValueError(f"F3: files per directory are {counts}, COUNTS says {COUNTS}")
    totals = {"files": t["files"], "lines": t["lines"], "import_edges": t["import_edges"],
              "reached": t["reach"]["files"], "depth": t["depth"]}
    if totals != TOTALS:
        raise ValueError(f"F3: the tree gives {totals}, TOTALS says {TOTALS}")
    unreached = sorted(a for a in counts if t["reach"]["areas"][a] != counts[a])
    if unreached != UNREACHED or t["roots"] != TOPS:
        raise ValueError(f"F3: directories not wholly reached: {unreached}; files nothing imports: {t['roots']}; "
                         f"UNREACHED and TOPS say {UNREACHED}, {TOPS}: re-read the card on reach")
    if [m for m, _ in t["fan_in"][:len(TOP)]] != TOP:
        raise ValueError(f"F3: the most imported files are {t['fan_in'][:len(TOP)]}, TOP says {TOP}")
    heaviest = [(a, b) for _, a, b in cross[:2]] + [("ForMathlib", "ForMathlib")]
    if heaviest != HEAVIEST or len(alone) != N_SELF_CONTAINED:
        raise ValueError(f"F3: the largest imports across directories are {cross[:2]}, and {alone} stand alone; "
                         f"HEAVIEST and N_SELF_CONTAINED say {HEAVIEST}, {N_SELF_CONTAINED}: re-read the matrix's note")
    if any(v for b, v in t["matrix"]["ForMathlib"].items() if b != "ForMathlib"):
        raise ValueError("F3: ForMathlib now imports another directory; re-read the card on depth and shape")
    if sorted(t["external"]) != ["Lean", "Mathlib"]:
        raise ValueError(f"F3: imports from outside the library are of {sorted(t['external'])}; the poster says "
                         "Mathlib and Lean")


def build():
    g = gln.load()
    t = g.tree
    names, cross, alone = read(g)
    check(g, names, cross, alone)
    A = t["areas"]
    inside = sum(t["matrix"][a][a] for a in names)
    across = sum(v for v, _, _ in cross)
    c = Canvas(ID, f"The library: {num(t['files'])} Lean files in {len(names)} directories, and which imports which",
               f"`{gln.REPO}` is {num(t['files'])} Lean files and {num(t['lines'])} lines, the challenge file apart, "
               f"in {len(names)} top-level directories and {g.lean_libs} Lake libraries. **Left**: the directories by "
               f"lines. **Right**: the {num(t['import_edges'])} `import` lines, as a matrix: the row's directory "
               f"imports the column's. {num(inside)} imports stay inside a directory, {num(across)} cross to another, "
               f"and {num(sum(t['external'].values()))} are of Mathlib or Lean. **Below**: what the solution module "
               f"`{t['solution_module']}` reaches. An import says that one file may use another's declarations, not "
               "that it does: this is the file graph, not the graph of which theorem uses which, which would need "
               "the export F1 describes. " + gln.NOT_BUILT,
               W, f"`diagrams/src/gln-tree.json`, written by `tools/scan-tree.py` from every Lean file of `{gln.REPO}` "
               f"at {gln.short(g.commit)}; `lakefile.toml` for the libraries. Every count is the diagram's own, "
               f"{gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    LW = 900
    XR = X0 + LW + G
    y0 = c.y
    row = 34

    # ---- left: sizes
    y = y0 + c.heading(X0, y0, "The directories, by lines")
    top = max(A[a]["lines"] for a in names)
    bw = LW - 250 - 300
    c.text(X0 + 250 + bw + 12, y + 2, "lines · files · share of lines", 12, "faint")
    y += 14
    for i, a in enumerate(names):
        yy = y + i * row
        c.text(X0, yy + 19, f"[[@{gln.TREE}{a}|`{a}`]]", 14)
        c.add(f'<rect x="{X0 + 250:.1f}" y="{yy + 6:.1f}" width="{max(bw * A[a]["lines"] / top, 1.5):.1f}" height="18" '
              f'rx="3" {lib.fs("blue-t", "blue")} stroke-width="1.4"/>', yy + 24)
        c.text(X0 + 250 + bw + 12, yy + 19, f"{num(A[a]['lines'])} · {num(A[a]['files'])} · "
               f"{100 * A[a]['lines'] / t['lines']:.1f}%", 13, "muted")
    yl = y + len(names) * row + 20

    # ---- right: the matrix
    y = y0 + c.heading(XR, y0, "Imports between directories: the row imports the column")
    label_w, head_h = 200, 150
    cell = (c.x1 - XR - label_w - 60) / len(names)
    mx, my = XR + label_w, y + head_h
    big = cross[0][0]
    for j, b in enumerate(names):           # column heads, turned
        cx = mx + j * cell + cell / 2
        c.add(f'<text transform="translate({cx + 4:.1f} {my - 10:.1f}) rotate(-50)" font-family="{lib.MONO}" '
              f'font-size="12" {lib.fill("muted")}>{b}</text>')
    for i, a in enumerate(names):
        yy = my + i * row
        c.text(XR, yy + 21, f"`{a}`", 13)
        for j, b in enumerate(names):
            v = t["matrix"][a][b]
            x = mx + j * cell
            if a == b:
                tok, ink = "blue-t", "blue"
            elif v >= big / 4:
                tok, ink = "amber-t", "amber"
            elif v:
                tok, ink = "panel", "ink"
            else:
                tok, ink = "bg", "faint"
            c.add(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cell:.1f}" height="{row}" {lib.fs(tok, "line")} '
                  f'stroke-width="1"/>', yy + row)
            if v:
                c.add(lib.render_line(x + cell / 2, yy + 21, [(num(v), "b" if a == b else "r", None)], 12, ink,
                                      anchor="middle"))
    c.blocks.append((XR, y, c.x1, my + len(names) * row, "matrix imports"))
    yr = my + len(names) * row + 14
    yr += c.legend(XR, yr, [("box", "blue", "inside one directory"),
                            ("box", "amber", f"across directories, at least a quarter of the largest ({num(big)})"),
                            ("box", "grey", "across directories, fewer")], title="Cells") + 10
    y = max(yl, yr) + 20

    # ---- below: reach
    y += c.heading(X0, y, f"What `{t['solution_module']}` reaches")
    third = (WW - 2 * G) / 3
    (hv, ha, hb), (_, a2, b2) = cross[0], cross[1]
    cards = [
        ("Everything", "green", [
            f"`{t['solution_module']}` imports, directly or through other files, **{num(t['reach']['files'])} of the "
            f"{num(t['files'])} files**: every file of every directory. It is also the only file that no other "
            "file imports.",
            "So the whole library is below the module the challenge is checked against. That says nothing of which "
            "files a given theorem's proof uses."]),
        ("Depth and shape", "blue", [
            f"The longest chain of imports below it is **{t['depth']} files** long.",
            f"The largest flows across directories are `{ha}` importing `{hb}` ({num(hv)}) and `{a2}` importing "
            f"`{b2}` ({num(cross[1][0])}). No directory stands alone: each imports another or is imported by one.",
            f"`ForMathlib` imports only itself ({num(t['matrix']['ForMathlib']['ForMathlib'])}) and Mathlib."]),
        ("The most imported files", "grey", [f"`{m}`: {num(n)}" for m, n in t["fan_in"][:5]]),
    ]
    h = max(c.card(0, 0, third, tt, b, acc, draw=False, size=13.5) for tt, acc, b in cards)
    for i, (tt, acc, b) in enumerate(cards):
        c.card(X0 + i * (third + G), y, third, tt, b, acc, h=h, size=13.5)
    return c
