"""T54 — The tactics: the words the proofs are written in, counted from the source text.

A Lean proof is written in tactics and checked as a term; the export holds the terms, so the tactics are only in
the sources. `tools/lean-tactics/tactics.py` counts, in every Lean file of the checkout, the words that open a
tactic step, by the lexical rule of the proof-posters plugin's `count-tactics.py`, and sorts each word into a
family. This poster draws the families, the directories, where each word is declared, and what the count finds
that a reader should know of: the `sorry` tokens, the searches left in, the words no family holds. The build fails
if the totals, a family's steps, the most used words, a directory's steps, the origins, the findings or the
declarations with the most steps differ from what is recorded here."""
import gln
import lib
from gln import num
from lib import Canvas

ID, SLUG = "T54", "tactics"

W = 3000
G = 30
RULE = 2                 # count-tactics.py's rule: a change of the rule is a re-reading of every number here
TOTALS = {"files": 129497, "declarations": 1564949, "with_by": 997015, "with_by_and_no_step": 22, "steps": 11905091,
          "classified": 11860378, "unclassified": 44713, "unclassified_words": 7875, "sorry_tokens": 516}
# Steps in each family, in the order drawn.
FAMILIES = {"structure": 6693770, "rewriting": 2138260, "simp": 1508617, "order": 548694, "algebra": 271109,
            "logic": 239489, "search": 139191, "combinators": 124384, "analysis": 90461, "casts": 77270,
            "project": 29129, "left-in": 4, "trust": 0}
TOP = ["have", "rw", "exact", "simp", "obtain", "refine", "simpa", "intro", "let", "omega"]   # the ten most written
# Steps by top-level directory, the challenge file as its own.
AREAS = {"AbcConjecture": 411375, "AbelianVarieties": 279252, "AlgebraicGeometry": 417348,
         "AnabelianGeometry": 2675471, "ArtinConjecture": 1900863, "AutomorphicForms": 492604, "Challenge.lean": 986,
         "ForMathlib": 58187, "Functoriality": 1805451, "GaussianModel": 2481371, "Motives": 108939,
         "PCurvature": 47777, "PadicHodgeTheory": 22995, "Reciprocity": 968719, "Results": 111553,
         "ZilberPink": 122200}
# Where the words of the families are declared as tactic syntax: (words, steps); None is "no declaration found".
ORIGINS = {"lean4": (93, 10640977), "mathlib": (78, 944150), "batteries": (9, 59558), "aesop": (1, 251),
           "project": (152, 29129), None: (10, 186313)}
SORRY = {"Challenge.lean": 516}          # every file that holds the token `sorry`, with how often
# Each step of the family left-in: (file, line). Each is the last arm of a `first | … | exact?` (band 4's card).
LEFT_IN = [("ArtinConjecture/AllFields/EveryField/Companions/OrderSemicontinuity.lean", 36),
           ("ArtinConjecture/AllFields/EveryField/MainConjecture/Theta/Koszul.lean", 101),
           ("ArtinConjecture/AllFields/EveryField/RankInduction/NumberedRoots/FrameVariables.lean", 122),
           ("ArtinConjecture/SolubleLayers/LinearMethod/Families/LimitFields/Characters.lean", 123)]
HEAVIEST = [("Classicality.End.allEnd", 793),
            ("AbsoluteGrothendieck.SenDataFromTilt.FieldOfNormsFaithful.artinSchreierIndexApprox_holds_atEveryPrime", 770),
            ("AbsoluteGrothendieck.SenDataFromTilt.FieldOfNormsFaithful.artinSchreierIndexApprox_holds", 736)]
WITH_BY = ["cusp_forms_are_covers", "cusp_forms_equiv_irreducible_representations"]   # theorems of Results with a `by`
# Counted by eye against the tool's numbers when this poster was written: (file, line, steps).
BY_EYE = [("Results/Main.lean", 122, 2), ("AbcConjecture/Foundations/DiagonalArgument/Boxes/Concentrator.lean", 19, 13)]

# The poster's own colours for the families it draws in the bars; the rest share one.
COLOUR = {"structure": "grey", "rewriting": "blue", "simp": "violet", "order": "teal", "algebra": "green",
          "logic": "brown", "search": "amber", "analysis": "pink"}
PACKAGE = {"lean4": "Lean", "mathlib": "Mathlib", "batteries": "Batteries", "aesop": "Aesop",
           "project": "the project", None: "no declaration found"}


def read(g):
    a = gln.load_tactics(g)
    origins = {}
    for w in a["words"]:
        k = w["origin"]["where"] if w["origin"] else None
        n, s = origins.get(k, (0, 0))
        origins[k] = (n + 1, s + w["steps"])
    left = [(f["file"], ln) for f in a["findings"] if f["family"] == "left-in" for ln in f["lines"]]
    trust = [f for f in a["findings"] if f["family"] == "trust"]
    return a, origins, left, trust


def check(g, a, origins, left, trust):
    if a["about"]["rule"] != RULE:
        raise ValueError(f"T54: the count is by rule {a['about']['rule']}, RULE says {RULE}; re-read every number")
    if a["totals"] != TOTALS:
        raise ValueError(f"T54: the totals are {a['totals']}, TOTALS says {TOTALS}")
    fam = {k: v["steps"] for k, v in a["families"].items()}
    if fam != FAMILIES or list(fam) != list(FAMILIES):
        raise ValueError(f"T54: the families' steps are {fam}, FAMILIES says {FAMILIES}")
    if sum(fam.values()) != a["totals"]["classified"]:
        raise ValueError("T54: the families do not add up to the classified steps")
    top = [w["word"] for w in a["words"][:len(TOP)]]
    if top != TOP:
        raise ValueError(f"T54: the most written words are {top}, TOP says {TOP}")
    areas = {k: v["steps"] for k, v in a["areas"].items()}
    if areas != AREAS or sum(areas.values()) != a["totals"]["steps"]:
        raise ValueError(f"T54: steps by directory are {areas}, AREAS says {AREAS}")
    if origins != ORIGINS:
        raise ValueError(f"T54: the words' origins are {origins}, ORIGINS says {ORIGINS}; re-read band 3")
    if origins["project"] != (a["families"]["project"]["words"], fam["project"]):
        raise ValueError("T54: the family `project` is not the words the checkout declares")
    if a["sorry_files"] != SORRY or a["sorry_files"].get(gln.CHALLENGE) != g.challenge.sorries:
        raise ValueError(f"T54: `sorry` is written in {a['sorry_files']}, SORRY says {SORRY}, and gln.py counts "
                         f"{g.challenge.sorries} in the challenge file; re-read the card on trust")
    if trust or fam["trust"]:
        raise ValueError(f"T54: steps of the family trust: {trust}; the poster says there are none: re-read the "
                         "card on trust")
    if left != LEFT_IN:
        raise ValueError(f"T54: the searches left in are at {left}, LEFT_IN says {LEFT_IN}; read each one and "
                         "re-read the card")
    heavy = [(h["name"], h["steps"]) for h in a["heaviest"][:len(HEAVIEST)]]
    if heavy != HEAVIEST:
        raise ValueError(f"T54: the declarations with the most steps are {heavy}, HEAVIEST says {HEAVIEST}")
    with_by = sorted(k for k, v in a["results"].items() if v["by"])
    if with_by != WITH_BY:
        raise ValueError(f"T54: the theorems of Results with a `by` are {with_by}, WITH_BY says {WITH_BY}")
    if sum(h["steps"] for h in a["histogram"]) != a["totals"]["steps"]:
        raise ValueError("T54: the histogram does not add up to the steps")
    u = gln.load_uses(g)
    if any("sorry" in x.lower() for x in u["axioms"]):
        raise ValueError(f"T54: the export's axioms are {u['axioms']}; the card on trust says none is `sorryAx`")
    return u


def share(n, of):
    p = 100 * n / of
    return f"{p:.1f}%" if p >= 0.05 or n == 0 else "<0.1%"


def bar_parts(fams, total):
    parts = [(fams.get(k, 0), COLOUR[k]) for k in COLOUR]
    return parts, total - sum(v for v, _ in parts)


def build():
    g = gln.load()
    a, origins, left, trust = read(g)
    u = check(g, a, origins, left, trust)
    t, F, about = a["totals"], a["families"], a["about"]
    by_word = {w["word"]: w for w in a["words"]}
    c = Canvas(ID, f"The tactics: {num(t['steps'])} tactic steps in {num(t['files'])} Lean files, by the word that "
               "opens each",
               "A Lean proof is written in tactics and checked as a term. The export the other trace posters read "
               "holds the terms; the tactics are only in the source text, and this poster reads them there. A "
               "**step** is a word that opens a tactic, found by indentation and a few marks (`by`, `;`, `<;>`, "
               "bullets): **a word, not an act**, so `simp` once is one step whether it closes one goal or forty. "
               "**Band 1**: the words sorted into families, the poster's own grouping. **Band 2**: the directories. "
               "**Band 3**: where each word is declared as syntax, in Lean, in Mathlib, or in the project itself. "
               "**Band 4**: what the count finds: `sorry`, searches left in, words no family holds, the longest "
               "proofs. Nothing here says what a tactic did, or how hard a proof is. " + gln.NOT_BUILT,
               W, "`diagrams/src/lean-tactics.json`, written by `tools/lean-tactics/tactics.py` from every Lean file "
               f"of `{gln.REPO}` at {gln.short(g.commit)}, the challenge file included, by rule {about['rule']} of "
               "the proof-posters plugin's `count-tactics.py`; the families are `tools/lean-tactics/families.toml`. "
               f"Every count is {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: the families
    y += c.heading(X0, y, f"1. The families: {num(t['classified'])} steps in {len(F)} families, "
                   f"{num(t['unclassified'])} in none")
    cols = [("Family", 150), ("What its words do, in the poster's words", 560), ("Steps", 130), ("Share", 90),
            ("Words written, of listed", 130), ("Its most written words, with their steps", 840)]
    rows = []
    for name, v in F.items():
        ws = [w for w in a["words"] if w["family"] == name][:7]
        rows.append({"cells": [f"**{name}**", v["say"], num(v["steps"]), share(v["steps"], t["steps"]),
                               f"{v['words']} of {v['listed']}",
                               " · ".join(f"`{w['word']}` {num(w['steps'])}" for w in ws) or "none written"],
                     "accent": COLOUR.get(name, "amber" if name in ("left-in", "trust", "project") else "grey")})
    th = c.table(X0, y, cols, rows)
    tw = sum(w for _, w in cols)
    hist = a["histogram"]
    labels, lo = [], 1
    for h in hist:
        labels.append(f"{lo}" if h["up_to"] == lo else (f"{lo} to {h['up_to']}" if h["up_to"] else f"over {lo - 1}"))
        lo = (h["up_to"] or 0) + 1
    kinds = a["kinds"]
    c.card(X0 + tw + G, y, WW - tw - G, "What is counted, and what is not", [
        f"**{num(t['declarations'])} declarations** are found in the text, {num(t['with_by'])} of them with a `by` "
        f"({share(t['with_by'], t['declarations'])}). A declaration with no `by` is proved or defined by a term and "
        "has no steps here: term-mode proofs are not counted.",
        f"Of the steps, {num(kinds['theorem']['steps'] + kinds['lemma']['steps'])} are in a `theorem` or `lemma`, "
        f"{num(kinds['def']['steps'] + kinds['abbrev']['steps'])} in a `def` or `abbrev`, "
        f"{num(kinds['instance']['steps'])} in an `instance`.",
        "**Steps per declaration**, of those with a step: " + "; ".join(
            f"{lab}: {num(h['declarations'])}" for lab, h in zip(labels, hist)) + ".",
        "**Not seen**: a tactic run inside another (the `simp` that `positivity` calls), and what a macro expands "
        "to beyond its own word. A step written to the right of its block is missed; a structure field with "
        "arguments after a tactic block is counted and lands with the words no family holds (band 4).",
        "A family is this poster's grouping, after the plugin's, with the words this library uses added "
        "(`tools/lean-tactics/families.toml`). It is not Lean's.",
    ], accent="amber", h=th, size=13.5)
    y += th + 44

    # ---- band 2: the directories
    y += c.heading(X0, y, "2. The directories: how each is written")
    y += c.para(X0, y, WW, "A row is a top-level directory, and the challenge file. The bar is the directory's steps "
                "by family, each bar drawn to the same width: it compares how the directories are written, not "
                "their sizes. `F3` draws the directories' files and imports.", 13.5, "muted") + 14
    names = sorted(a["areas"], key=lambda k: (-a["areas"][k]["steps"], k))
    NW, CW = 250, [130, 220, 110, 150, 110]
    BX = X0 + NW + sum(CW) + 20
    BW = WW - NW - sum(CW) - 20 - 620
    heads = ["steps", "declarations with a `by`, of all", "steps to a `by`", "the project's tactics", "in no family"]
    cx = X0 + NW
    for hd, w in zip(heads, CW):
        c.para(cx, y, w - 10, hd, 12, "faint")
        cx += w
    c.text(BX, y + 12, "steps by family", 12, "faint")
    c.text(BX + BW + 20, y + 12, "most written words", 12, "faint")
    y += 40
    row = 34
    for i, k in enumerate(names):
        v = a["areas"][k]
        yy = y + i * row
        label = gln.at(k) if k == gln.CHALLENGE else f"[[@{gln.TREE}{k}|`{k}`]]"
        c.text(X0, yy + 20, label, 14)
        cells = [num(v["steps"]), f"{num(v['with_by'])} of {num(v['declarations'])}",
                 f"{v['steps'] / v['with_by']:.1f}", num(v["families"].get("project", 0)),
                 num(v["families"].get("unclassified", 0))]
        cx = X0 + NW
        for s, w in zip(cells, CW):
            c.text(cx, yy + 20, s, 13, "muted")
            cx += w
        parts, rest = bar_parts(v["families"], v["steps"])
        xs = gln.bar(c, BX, yy + 7, BW, 18, parts, total=v["steps"])
        c.add(f'<rect x="{xs[-1]:.1f}" y="{yy + 7:.1f}" width="{BW * rest / v["steps"]:.1f}" height="18" '
              f'{lib.fs("bg", "line")} stroke-width="1.4"/>', yy + 25)
        c.text(BX + BW + 20, yy + 20, " · ".join(f"`{w}` {100 * n / v['steps']:.0f}%" for w, n in v["top"][:5]),
               13, "muted")
    c.blocks.append((X0, y, c.x1, y + len(names) * row, "table directories"))
    y += len(names) * row + 14
    y += c.legend(X0, y, [("box", COLOUR[k], k) for k in COLOUR]) + 6
    y += c.para(X0, y, WW, "The unfilled end of a bar: combinators, casts, the project's own tactics, left-in, and "
                "the words in no family.", 13, "muted") + 40

    # ---- band 3: where the words are declared
    n_words = sum(n for n, _ in origins.values())
    y += c.heading(X0, y, f"3. Where the {n_words} words of the families are declared as tactic syntax")
    half = (WW - G) / 2
    cols = [("Word", 170), ("Family", 130), ("Steps", 120), ("Declarations that write it", 150),
            ("Declared in", 130), ("At", 0)]
    cols[-1] = ("At", half - sum(w for _, w in cols))
    rows = []
    for w in a["words"][:28]:
        o = w["origin"]
        rows.append({"cells": [f"`{w['word']}`", w["family"], num(w["steps"]), num(w["declarations"]),
                               PACKAGE[o["where"]] if o else "not found", gln.origin_link(o) if o else ""],
                     "accent": COLOUR.get(w["family"], "grey")})
    y0 = y
    c.text(X0, y + 14, "The 28 most written words", 14, "muted", bold=True)
    th1 = c.table(X0, y + 26, cols, rows) + 26
    mine = [w for w in a["words"] if w["family"] == "project"]
    c.text(X0 + half + G, y + 14, f"The project's own: the 28 most written of {len(mine)}", 14, "muted", bold=True)
    cols2 = [("Word", 220), ("Steps", 110), ("Declarations that write it", 150), ("How declared", 130), ("At", 0)]
    cols2[-1] = ("At", half - sum(w for _, w in cols2))
    rows2 = [{"cells": [f"`{w['word']}`", num(w["steps"]), num(w["declarations"]), f"`{w['origin']['by']}`",
                        gln.origin_link(w["origin"], text=f"{w['origin']['file']}:{w['origin']['line']}")],
              "accent": "amber"} for w in mine[:28]]
    th2 = c.table(X0 + half + G, y + 26, cols2, rows2) + 26
    y += max(th1, th2) + G
    order = ["lean4", "mathlib", "batteries", "aesop", "project", None]
    pd = a["project_declared"]
    notes = [
        ("By where the word is declared", "teal",
         [f"**{PACKAGE[k][0].upper() + PACKAGE[k][1:]}**: {origins[k][0]} word{'s' if origins[k][0] != 1 else ''}, "
          f"{num(origins[k][1])} steps "
          f"({share(origins[k][1], t['classified'])} of the steps in a family)." for k in order]
         + ["No declaration found: " + ", ".join(f"`{w['word']}`" for w in a["words"] if not w["origin"])
            + ". The rule looks for a `syntax`, `macro` or `elab` line whose first atom is the word; these are "
            "declared some other way (a parser Lean builds in, a `!` that is an atom of its own)."]),
        ("The project's own tactics", "amber",
         [f"The checkout declares tactic syntax for {pd['words']} words in {pd['declarations']} `syntax`, `macro` and "
          f"`elab` lines. {len(mine)} of them are written as a step somewhere, {num(F['project']['steps'])} steps in "
          f"all ({share(F['project']['steps'], t['steps'])} of every step); {len(pd['never_counted'])} are never "
          f"counted as a step (helpers that other macros call, or written where the rule does not look); "
          f"{len(pd['also_library'])} are also the library's words and are counted as the library's.",
          f"The most written, `{mine[0]['word']}`, opens {num(mine[0]['steps'])} steps in "
          f"{num(mine[0]['declarations'])} declarations. What a project tactic expands to is not counted: its own "
          "word is one step.",
          "A word the project declares is also an ordinary word (`small`, `val`, `level`, `free`): where one opens a "
          "line of a structure after a tactic block, the rule counts a field as a step. The numbers on the right "
          "above are upper bounds for such words."]),
        ("How an origin is found", "grey",
         ["The first declaration of the word as `tactic` syntax, or failing one as `conv` syntax: in Lean, then Batteries, then Mathlib, "
          "then the other packages `lake-manifest.json` pins, each at its pinned revision; then in the checkout. "
          "The rule is this repository's (`tools/lean-tactics/tactics.py`), and lexical: it does not know which "
          "declaration is in scope where a word is written, so a word declared twice is given to the first.",
          f"The library is read at the revisions `T53` reads: Lean at {gln.short(about['sources']['lean4'])}, "
          f"Mathlib at {gln.short(about['sources']['mathlib'])}, Batteries at "
          f"{gln.short(about['sources']['batteries'])}."]),
    ]
    nw = (WW - 2 * G) / 3
    hn = max(c.card(0, 0, nw, ti, b, ac, draw=False, size=13.5) for ti, ac, b in notes)
    for i, (ti, ac, b) in enumerate(notes):
        c.card(X0 + i * (nw + G), y, nw, ti, b, ac, h=hn, size=13.5)
    y += hn + 44

    # ---- band 4: findings
    y += c.heading(X0, y, "4. What the count finds")
    never = [w for w in ("sorry", "admit", "native_decide") if w in a["never_seen"]]
    eye = "; ".join(f"{gln.at(f, ln)} ({n} steps)" for f, ln, n in BY_EYE)
    cards = [
        ("Trust: no step closes a goal without a proof", "green", [
            "The family **trust** is " + ", ".join(f"`{w}`" for w in never) + f": none of the {len(never)} is "
            "written as a tactic step in any file.",
            f"The token `sorry` is written {num(t['sorry_tokens'])} times, all in {gln.at(gln.CHALLENGE)}, as a term: "
            "the challenge states each theorem with `sorry` in place of its proof (`F2`). No other Lean file holds "
            "the token.",
            "The text is a hint; the term is the fact. The export's axioms, as `T1` reads them, are "
            + ", ".join(f"`{x}`" for x in u["axioms"]) + " under every theorem, and no other: no `sorryAx`, and "
            "nothing a `native_decide` would leave."]),
        ("Left in: four `exact?`, each a last resort", "amber", [
            f"`exact?` asks Lean to search for a proof and is normally replaced by what it finds. It is written "
            f"{len(left)} times:"]
            + [gln.at(f, ln) for f, ln in left]
            + ["Each is the last arm of a `first | … | exact?`: it runs only if the arms before it fail. Whether "
               "one ever runs, only Lean elaborating the file can say."]),
        (f"In no family: {num(t['unclassified'])} steps under {num(t['unclassified_words'])} words", "grey", [
            f"{share(t['unclassified'], t['steps'])} of the steps. The most frequent: "
            + ", ".join(f"`{x['word']}` {num(x['steps'])}" for x in a["unclassified"][:14]) + ".",
            "Read from the top, these are not tactics. `map_mul'`, `add_mem'`, `right_inv` and the like are fields "
            "of a structure, written with arguments after a tactic block: the rule's known misreading. Single "
            "letters are names that open a continued line.",
            "A tactic the families file lacks would be here too; below the words shown, the list was not read "
            "word by word."]),
        ("The 29 theorems, and a check by eye", "blue", [
            f"Of the {len(a['results'])} theorems of `{gln.NS}`, {len(a['results']) - len(WITH_BY)} are proved by a "
            "term: they name the theorem that does the work (`T2` to `T30` follow it). "
            + " and ".join(f"`{k}`" for k in WITH_BY) + " have a `by`, of "
            + " and ".join(str(sum(a["results"][k]["steps"].values())) for k in WITH_BY) + " steps.",
            f"{num(t['with_by_and_no_step'])} declarations have a `by` and no step the rule finds.",
            f"Counted by eye against the tool when this poster was written, and the same: {eye}. Two declarations "
            "of 1.5 million: a check that the rule is read rightly, not a measure of its error."]),
    ]
    kw = (WW - 3 * G) / 4
    hk = max(c.card(0, 0, kw, ti, b, ac, draw=False, size=13.5) for ti, ac, b in cards)
    for i, (ti, ac, b) in enumerate(cards):
        c.card(X0 + i * (kw + G), y, kw, ti, b, ac, h=hk, size=13.5)
    y += hk + G
    c.text(X0, y + 14, f"The {len(a['heaviest'])} declarations with the most steps", 14, "muted", bold=True)
    y += 26
    cols = [("Declaration", 1010), ("Kind", 100), ("Steps", 90), ("In", 870), ("Its most written words", 0)]
    cols[-1] = ("Its most written words", WW - sum(w for _, w in cols))
    rows = [[f"`{gln.fit(h['name'], 990, 13.5)}`", h["kind"], num(h["steps"]),
             gln.at(h["file"], h["line"], text=gln.fit(f"{h['file']}:{h['line']}", 850, 13.5)),
             " · ".join(f"`{w}` {n}" for w, n in h["top"])] for h in a["heaviest"]]
    y += c.table(X0, y, cols, rows)
    c.ymax = max(c.ymax, y)
    return c
