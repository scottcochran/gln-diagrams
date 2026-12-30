"""T32 — What the gates say: the statements of the gates of the shared chain, and of the other first gates.

T2 to T31 name the gates under the theorems of `Results` and stop at their names. This poster quotes what each
gate of the chain 23 theorems share states, from its file at the pinned commit, and where its proof names the
next gate; then the statement of the first gate under each of the other theorems. The build fails if a gate's
file, line or statement differs from what is recorded here, if the line that names the next gate moves, or if
the chain in `lean-traces.json` is no longer these gates."""
import hashlib
import re

import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T32", "gates"

W = 3000
G = 32
# Each gate drawn: its file, the line that declares it, the lines of its statement, and the first twelve
# characters of the sha256 of the statement's text. The first nine are the shared chain, in order.
STATEMENTS = {
    "ArtinAllFields.EF.heads": ("ArtinConjecture/AllFields/EveryField/Main.lean",
        19, 1, "b5842b5595ba"),
    "ArtinAllFields.EF.main_theorems_of_automorphyLifting_input": ("ArtinConjecture/AllFields/EveryField/Assembly.lean",
        5, 1, "1606cbbb7d42"),
    "ArtinSoluble.L.middleAt": ("ArtinConjecture/SolubleLayers/Complements/LinearMethod/Assembly.lean",
        20, 1, "80e452e8648a"),
    "ArtinSoluble.L.Multivectors.exists_local": ("ArtinConjecture/SolubleLayers/LinearMethod/Multivectors/Construction/LocalCompatibility.lean",
        11, 2, "602da2ee17f7"),
    "ArtinSoluble.L.BerkovichSpaces.exists_multivector": ("ArtinConjecture/SolubleLayers/LinearMethod/PerfectoidPolydiscs/MultivectorExistence.lean",
        8, 1, "bbf46a8dab09"),
    "ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates": ("ArtinConjecture/SolubleLayers/LinearMethod/PerfectoidPolydiscs/DistinctLegs.lean",
        22, 11, "5979bfd0d176"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors": ("ArtinConjecture/SolubleLayers/LinearMethod/PerfectoidPolydiscs/IteratedIntegrals/Main.lean",
        7, 3, "bd9f08128219"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors": ("ArtinConjecture/SolubleLayers/LinearMethod/PerfectoidPolydiscs/IteratedIntegrals/HolomorphicVectors.lean",
        63, 1, "9859a8de92fc"),
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks": ("ArtinConjecture/SolubleLayers/LinearMethod/PerfectoidPolydiscs/IteratedIntegrals/Blocks.lean",
        88, 6, "43ff49344dd2"),
    "PCurvatureTheory.grothendieck": ("PCurvature/Main.lean",
        6, 1, "d57f71ef7bbe"),
    "GaussianFoundations.Points.main": ("GaussianModel/RationalPoints/Main.lean",
        10, 1, "d2216eac0bf1"),
    "AbelianMotives.shtukas": ("Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean",
        10, 1, "72bcb5ef78f6"),
    "MainClauses.ArithmeticGeometry.Ring.monodromy": ("Results/Clauses/PadicHodgeTheory/PeriodRings/MonodromyTheorem.lean",
        189, 1, "4e325b2b0aec"),
    "ArthurParameters.ramanujan_conjecture_arthur_form": ("GaussianModel/ArthurParameters/Main.lean",
        9, 1, "feed5fb70d68"),
    "ArthurParameters.generic_tempered_of_iwahori_fixed": ("GaussianModel/ArthurParameters/Ramified/Main.lean",
        9, 1, "7bb39e392879"),
}
# For each gate of the shared chain but the last: the line of its proof that names the next gate (a word equal
# to the last part of the next gate's name), or None where the proof does not name it.
CALLS = {
    "ArtinAllFields.EF.heads": 19,
    "ArtinAllFields.EF.main_theorems_of_automorphyLifting_input": None,
    "ArtinSoluble.L.middleAt": None,
    "ArtinSoluble.L.Multivectors.exists_local": 14,
    "ArtinSoluble.L.BerkovichSpaces.exists_multivector": 9,
    "ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates": 34,
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors": 14,
    "ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors": 72,
}
N_SHARED = 9


def digest(d):
    return hashlib.sha256("\n".join(d.statement).encode()).hexdigest()[:12]


def read(g, A):
    """The gates to draw: the chain most theorems share, then the first gate of each other theorem's chain."""
    first = tracing.first_gates(A)
    common = max(first, key=lambda k: (len(first[k]), k))
    chain = A["traces"][first[common][0]]["gates"]["chain"]
    cards = [(c, None) for c in chain]
    for t in g.theorems:
        c = A["traces"][t.name]["gates"]["chain"][0]
        if c["name"] != common and not c["name"].startswith(gln.NS + ".") \
                and c["name"] not in [x[0]["name"] for x in cards]:
            cards.append((c, first[c["name"]]))
    decls = {c["name"]: gln.read_decl(c["where"], c["name"]) for c, _ in cards}
    calls = {}
    for (c, _), (nx, _) in zip(cards[:len(chain) - 1], cards[1:len(chain)]):
        d = decls[c["name"]]
        word = re.compile(r"(?<![\w'])" + re.escape(nx["name"].split(".")[-1]) + r"(?![\w'])")
        hit = next((k for k, ln in enumerate(d.proof) if word.search(ln)), None)
        calls[c["name"]] = None if hit is None else d.proof_line + hit
    return chain, cards, decls, calls


def check(A, chain, cards, decls, calls):
    got = {n: (d.path, d.line, len(d.statement), digest(d)) for n, d in decls.items()}
    if got != STATEMENTS or list(got) != list(STATEMENTS):
        diff = sorted(n for n in set(got) | set(STATEMENTS) if got.get(n) != STATEMENTS.get(n))
        raise ValueError(f"T32: the statements of {diff} are now {[got.get(n) for n in diff]}, STATEMENTS says "
                         f"{[STATEMENTS.get(n) for n in diff]}: re-read what the poster quotes")
    if calls != CALLS or len(chain) != N_SHARED:
        raise ValueError(f"T32: the lines naming the next gate are {calls} over {len(chain)} gates; CALLS and "
                         f"N_SHARED say {CALLS}, {N_SHARED}")
    if any(d.kind != "theorem" for d in decls.values()):
        raise ValueError("T32: a gate drawn is not declared with `theorem`; the poster calls each a theorem")
    for (c, _), (nx, _) in zip(cards[:len(chain) - 1], cards[1:len(chain)]):
        direct = nx["distance"] == c["distance"] + 1
        if direct != (calls[c["name"]] is not None):
            raise ValueError(f"T32: {c['name']} is {nx['distance'] - c['distance']} references above the next "
                             f"gate, and its proof names it on line {calls[c['name']]}: the text and the export "
                             "no longer agree on whether the reference is direct; re-read the card")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    chain, cards, decls, calls = read(g, A)
    check(A, chain, cards, decls, calls)
    IDS = tracing.ids(g)
    first = tracing.first_gates(A)
    common = chain[0]["name"]
    c = Canvas(ID, f"What the gates say: the {N_SHARED} gates {len(first[common]) + 1} theorems share, and the "
               "other first gates, as their files state them",
               "T2 to T31 follow each theorem of `Results` down to its **gates**, the declarations every chain of "
               "references from the theorem to what is behind them must pass through, and stop at their names. "
               "Here each gate's statement is quoted from its file. **Above**: the chain of gates under "
               f"{len(first[common]) + 1} theorems, from the first down, each with the line of its proof that "
               "names the next. **Below**: the first gate under each of the other theorems. **A statement is "
               "quoted as its author wrote it: the variables it uses and the names it mentions are declared "
               "elsewhere and are not opened here, so no card says what a statement means.** " + gln.NOT_BUILT,
               W, f"The files of `{gln.REPO}` at {gln.short(g.commit)}, each read from git at that commit; a "
               f"declaration and its statement are {gln.LEXICAL}. Which declarations are gates, and what they "
               "stand before: `diagrams/src/lean-traces.json` (T2 to T31).",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S, LEAD = 12.5, 19
    sizes = {}
    for t in first[common]:
        cc = A["traces"][t]["gates"]["chain"]
        for k, x in enumerate(cc[len(cc) - len(chain):]):
            sizes.setdefault(x["name"], []).append(x["gates"])

    def quote(x, yy, d, maxw, first_line=None):
        """The lines of a statement, in the code face, each linked to its line of the file."""
        for k, ln in enumerate(d.statement):
            text = gln.fit(ln.replace("\t", "  "), maxw, S)
            lead = len(text) - len(text.lstrip(" "))
            c.add(lib.render_line(x + lib.width(" " * lead, S, "m"), yy + k * LEAD,
                                  [(text.lstrip(" "), "m", "@" + gln.url(d.path, d.line + k))], S, "ink"))
        return len(d.statement) * LEAD

    def gate_card(x, yy, w, cd, head, foot, accent, draw=True):
        d = decls[cd["name"]]
        h = 16 + 22 + 22 + len(d.statement) * LEAD + 10 + (len(foot) * 20 + 8 if foot else 0) + 8
        if not draw:
            return h
        c.rect(x, yy, w, h, accent)
        c.add(lib.render_line(x + 16, yy + 28, [(gln.fit(cd["name"], w - 32, 15), "mb", None)], 15, accent))
        c.text(x + 16, yy + 50, head + " · " + gln.at(d.path, d.line, text=f"{d.path}:{d.line}"), 12.5, "muted")
        ty = yy + 76
        c.add(f'<rect x="{x + 16:.1f}" y="{ty - 16:.1f}" width="{w - 32:.1f}" '
              f'height="{len(d.statement) * LEAD + 8:.1f}" rx="4" {lib.fs("bg", "line")} stroke-width="1"/>',
              ty + len(d.statement) * LEAD)
        quote(x + 28, ty, d, w - 56)
        fy = ty + len(d.statement) * LEAD + 16
        for k, s in enumerate(foot):
            if isinstance(s, tuple):                        # a quoted line of the proof
                lab, ln_no = s
                c.text(x + 16, fy + k * 20, lab, 12.5, "muted")
                off = lib.text_width(lab, 12.5) + 10
                src = gln.source(d.path).split("\n")[ln_no - 1].strip()
                c.add(lib.render_line(x + 16 + off, fy + k * 20,
                                      [(gln.fit(src, w - 48 - off, 12), "m", "@" + gln.url(d.path, ln_no))], 12,
                                      "ink"))
            else:
                c.text(x + 16, fy + k * 20, s, 12.5, "muted")
        return h

    # ---- band 1: the shared chain
    y += c.heading(X0, y, f"1. The chain under {len(first[common]) + 1} theorems: {N_SHARED} gates, from the first "
                   "down")
    for k, (cd, _) in enumerate(cards[:len(chain)]):
        d = decls[cd["name"]]
        rng = sizes[cd["name"]]
        before = num(rng[0]) if min(rng) == max(rng) else f"{num(min(rng))} to {num(max(rng))}"
        head = f"gate {k + 1} of {N_SHARED} · stands before {before} declarations"
        n_proof = d.end - d.proof_line + 1
        foot = []
        if k < len(chain) - 1:
            nx = cards[k + 1][0]
            if calls[cd["name"]] is not None:
                foot.append((f"Its proof names the next gate on line {calls[cd['name']]}:", calls[cd["name"]]))
            else:
                foot.append(f"Its proof does not name the next gate, which is {nx['distance'] - cd['distance']} "
                            "references further down.")
        foot.append(f"The declaration is {d.end - d.line + 1} lines of its file, lines {d.line} to {d.end}; the "
                    f"statement is {len(d.statement)} of them.")
        h = gate_card(X0, y, WW, cd, head, foot, "amber")
        y += h
        if k < len(chain) - 1:
            c.arrow([(X0 + 80, y), (X0 + 80, y + 26)], "amber", label="its largest gate", lsize=11, loff=(70, 0))
            y += 26
    y += 34

    # ---- band 2: the other first gates
    others = cards[len(chain):]
    y += c.heading(X0, y, f"2. The first gate under each of the other theorems: {len(others)}")
    cw = (WW - G) / 2
    ys = [y, y]
    for cd, who in others:
        k = 0 if ys[0] <= ys[1] else 1
        head = "first gate under " + " ".join(f"`{IDS[t]}` `{t}`" for t in who) + \
            f" · stands before {num(cd['gates'])}"
        ys[k] += gate_card(X0 + k * (cw + G), ys[k], cw, cd, head, [], "blue") + 18
    y = max(ys) + 16

    # ---- band 3: how to read it
    y += c.heading(X0, y, "3. How to read these")
    third = (WW - 2 * G) / 3
    one_line = [n for n, d in decls.items() if len(d.statement) == 1 and not re.search(r"[(\[{]", d.statement[0])]
    notes = [
        ("Quoted, not opened", "grey", [
            "Each statement is the text of its declaration up to `:=`, as the file has it at the pinned commit, "
            "with its line breaks; a line too long for the card is cut and ends ` …`. Each line links to its "
            "line of the file.",
            "A statement uses variables declared above it in its file and names declared elsewhere. They are not "
            "shown, so what is quoted is not a closed proposition, and nothing here says what it means.",
        ]),
        ("Names for statements", "amber", [
            f"{len(one_line)} of the {len(decls)} statements drawn have no binder at all: they are a name, or "
            "names joined by `∧`, for a proposition defined elsewhere: " + ", ".join(
                f"`{n.split('.')[-1]}`" for n in one_line) + ".",
            "That such a gate is where a headline statement is put together from its parts is this poster's "
            "reading of that text. The poster does not follow the names.",
        ]),
        ("Text and export", "green", [
            "Whether a gate's proof names the next gate is read from the text: a word equal to the last part of "
            "the next gate's name. Whether the next gate is one reference below is read from the export (T2).",
            f"**The two agree for every gate of the chain**: {sum(1 for v in calls.values() if v is not None)} "
            f"name the next gate and are one reference above it, "
            f"{sum(1 for v in calls.values() if v is None)} do neither. The build fails if they stop agreeing.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, b, acc, draw=False, size=13.5) for tt, acc, b in notes)
    for i, (tt, acc, b) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, b, acc, h=h, size=13.5)
    return c
