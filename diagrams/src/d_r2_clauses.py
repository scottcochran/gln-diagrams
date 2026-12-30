"""R2 — Every clause: the statements of the theorems of `Results`, conjunct by conjunct.

Each theorem that restates no other is a conjunction. This poster lists the conjuncts of each, as text cut to the
card's width, and links each to the line of `Challenge.lean` where the proposition it names is declared, where the
poster's rule finds one. The build fails if the number of clauses, the number whose declaration is found, or the
clauses with none differ from what is recorded here."""
import gln
import lib
from gln import at, num
from lib import Canvas

ID, SLUG = "R2", "clauses"

W = 3400
G = 32
NCOLS = 4
S = 11.5
LEAD = 17
N_CLAUSES = 251
N_DECLARED = 237
# The clauses whose first name gln.read_challenge finds no declaration for, as (theorem, first name): a local term,
# a name of Mathlib's, or a declaration the rule does not see.
ABSENT = [
    ("words", "MainClauses.ArithmeticGeometry.AutomorphicFormDictionary"),
    ("riemann_hypothesis_standard_and_pairs", "_root_.RiemannHypothesis"),
    ("cusp_forms_equiv_irreducible_representations", "Same"),
    ("cusp_forms_equiv_irreducible_representations", "Isogenous"),
    ("cusp_forms_equiv_irreducible_representations", "r.Gives"),
    ("section_conjecture_theorem", "AlgebraicGeometry.SmoothOfRelativeDimension"),
    ("section_conjecture_theorem", "AlgebraicGeometry.IsProper"),
    ("section_conjecture_theorem", "AlgebraicGeometry.GeometricallyConnected"),
    ("section_conjecture_theorem", None),
    ("section_conjecture_theorem", "MainClauses.AnabelianReciprocity.AnabelianReciprocityLaw.LObjectEntirenessCriterion"),
    ("shtukas_definition", "GaussianFoundations.Crossings"),
    ("shtukas_definition", "B.R.curve.square.thin.NeBot"),
    ("arthurForm", "Nonempty"),
    ("arthurForm", "G.InSpectrum"),
]
ACCENT = {"Results/Main.lean": "blue", "Results/Definitions.lean": "teal", "Results/Beyond.lean": "brown"}


def check(g, ts):
    n = sum(len(t.clauses) for t in ts)
    if n != N_CLAUSES:
        raise ValueError(f"R2: {n} clauses, N_CLAUSES says {N_CLAUSES}; re-read the statements of Results/*.lean")
    absent = [(t.name, h) for t in ts for h in t.heads if not (h and gln.defined_at(g, h))]
    if absent != ABSENT:
        raise ValueError(f"R2: the clauses with no declaration found are {absent}, ABSENT says {ABSENT}")
    if n - len(absent) != N_DECLARED:
        raise ValueError(f"R2: {n - len(absent)} clauses name a declaration found, N_DECLARED says {N_DECLARED}")


def card(c, g, t, x, y, w, draw=True):
    acc, pad = ACCENT[t.file], 14
    h = 14 + 22 + 22 + len(t.clauses) * LEAD + 10
    if not draw:
        return h
    gln.anchored(c, t.name, x, y, w, h, acc)
    c.rect(x, y, w, h, acc, tint=False)
    c.add(lib.render_line(x + pad, y + 27, [(t.name, "mb", None)], 14, acc))
    c.text(x + pad, y + 48, f"{len(t.clauses)} clause{'s' if len(t.clauses) != 1 else ''} · "
           f"{at(gln.CHALLENGE, t.ch_line, t.ch_end)} · {at(t.file, t.line, t.end)}", 12, "muted")
    cy = y + 58
    nw = lib.width("00", S, "m") + 10
    for i, (cl, head) in enumerate(zip(t.clauses, t.heads), 1):
        line = gln.defined_at(g, head) if head else None
        c.add(lib.render_line(x + pad + nw - 10, cy + 12, [(str(i), "m", None)], S, "faint", anchor="end"))
        text = gln.fit(cl, w - 2 * pad - nw, S)
        c.add(lib.render_line(x + pad + nw, cy + 12, [(text, "m", "@" + gln.url(gln.CHALLENGE, line) if line else None)],
                              S, "ink" if line else "muted"))
        cy += LEAD
    c.add("</g>")
    return h


def build():
    g = gln.load()
    ts = [t for t in g.theorems if not t.composite]
    others = [t for t in g.theorems if t.composite]
    check(g, ts)
    c = Canvas(ID, f"Every clause: the {len(ts)} statements of `Results` that restate no other, conjunct by conjunct",
               f"Each of these {len(ts)} theorems is a conjunction; together they have {num(N_CLAUSES)} clauses. A "
               "clause is a conjunct reached by splitting the statement at `∧`, going into parentheses, into the "
               "body of a `∀` or `∃` and into the conclusion of `→`: the binders and hypotheses a clause stands "
               "under are not shown, so a row is the clause's own text and not a statement that can be read alone. "
               "A row too long for its card is cut, with ` …`. "
               f"**{N_DECLARED} clauses** name a proposition that the poster finds declared in `Challenge.lean`, and "
               f"the row links to that line: what the clause says is written there, not here. The other "
               f"{N_CLAUSES - N_DECLARED}, in grey, are local terms, names of Mathlib's, or declarations the "
               f"poster's rule does not see. The {len(others)} theorems that restate others "
               f"({', '.join(f'`{t.name}`' for t in others)}) add no clause; R1 draws them. " + gln.NOT_BUILT,
               W, f"`{gln.REPO}` at {gln.short(g.commit)} (`Challenge.lean`, `Results/Main.lean`, "
               "`Results/Definitions.lean`, `Results/Beyond.lean`). Every row is quoted from the statement, cut "
               f"where marked. The split into clauses and the declaration lines are the diagram's own, {gln.LEXICAL}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    cw = (c.x1 - c.x0 - (NCOLS - 1) * G) / NCOLS
    ys = [c.y] * NCOLS
    for t in ts:                                   # each card to the shortest column, the leftmost on a tie
        k = min(range(NCOLS), key=lambda i: (ys[i], i))
        ys[k] += card(c, g, t, c.x0 + k * (cw + G), ys[k], cw) + G
    y = max(ys) + 4
    c.legend(c.x0, y, [("box", "blue", "`Results/Main.lean`"), ("box", "teal", "`Results/Definitions.lean`"),
                       ("box", "brown", "`Results/Beyond.lean`")])
    return c
