"""T45 — One statement interpreted: `PCurvatureTheory.Grothendieck` read clause by clause.

T36 to T42 quote the text each first gate is stated in and say nothing of what it means. Of the seven, one is
small enough to read whole: `PCurvatureTheory.grothendieck` is stated in three declarations, eleven lines. This
poster sets each of those lines beside what it says in ordinary mathematical words, and the statement beside the
conjecture it is named for.

The readings are this poster's own words (`READING`): no source read at build time says them, and no Lean checks
them. What the build does check is that they are still readings of this text: each is tied to the lines it reads
by their numbers, the hash of each declaration's text is recorded, and every piece of Lean a reading quotes must
occur in the lines it reads. If the text changes, the build stops until the readings are re-read."""
import gating
import interpreting
import gln
import lib
import reading
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T45", "interpreted"

W = 3000
G = 32
GATE = "PCurvatureTheory.grothendieck"
THEOREM = "p_curvature_theorem"

# The declarations read: file, line, lines, sha256[:12] of the text. A change here means: re-read READING.
STATEMENTS = {
    "PCurvatureTheory.higher": ("PCurvature/Statement/Curvature.lean", 8, 3, "efbf7d986acc"),
    "PCurvatureTheory.ZeroCurvature": ("PCurvature/Statement/Curvature.lean", 12, 2, "332564dc3606"),
    "PCurvatureTheory.Grothendieck": ("PCurvature/Statement.lean", 10, 6, "4c9cc145d56d"),
}
# The other first gates: the declarations T36 to T42 quote for each, and their lines.
COUNTS = {"ArtinAllFields.EF.heads": (132, 347),
 "ArthurParameters.ramanujan_conjecture_arthur_form": (31, 101),
 "ArthurParameters.generic_tempered_of_iwahori_fixed": (29, 87),
 "PCurvatureTheory.grothendieck": (3, 11),
 "MainClauses.ArithmeticGeometry.Ring.monodromy": (57, 154),
 "GaussianFoundations.Points.main": (60, 309),
 "AbelianMotives.shtukas": (143, 651)}
# The poster on which each first gate is read, in the order of COUNTS; this one is read here.
READ_ON = ["T46", "T47", "T48", None, "T49", "T50", "T51"]
# The clauses of the theorem of `Results` above the gate, and which of them is the statement read here.
CITED = (12, 6)

# The poster's own readings. For each declaration, in the order read: the first and last of its lines a reading
# covers (from 1), the pieces of Lean the reading quotes, each of which must occur in those lines, and the reading.
READING = {
    "PCurvatureTheory.higher": [
        (1, 1, ["(q : R[X])", "(A : Matrix ι ι R[X])", "ℕ → Matrix ι ι R[X]"],
         "From a polynomial `q` and a square matrix `A` of polynomials, a sequence of matrices of polynomials, "
         "one for each natural number. The ring `R` of coefficients and the index set `ι` are the file's "
         "variables: any commutative ring, any finite set."),
        (2, 2, ["| 0 => 1"],
         "The sequence starts at the identity matrix."),
        (3, 3, ["(higher q A n).map derivative", "(n : R[X]) * derivative q", "higher q A n * A"],
         "Each next matrix is `q` times the last one differentiated entry by entry, minus `n q′` times the last "
         "one, plus the last one times `A`. In symbols: H₀ = 1 and Hₙ₊₁ = q·Hₙ′ − n·q′·Hₙ + Hₙ·A."),
    ],
    "PCurvatureTheory.ZeroCurvature": [
        (1, 1, ["(p : ℕ)", ": Prop"],
         "A condition on `q`, `A` and a natural number `p`."),
        (2, 2, ["(p : R) ∣", "(higher q A p i j).coeff k"],
         "Every coefficient of every entry of the `p`-th matrix of the sequence is divisible by `p` in `R`: "
         "the matrix H_p vanishes modulo `p`."),
    ],
    "PCurvatureTheory.Grothendieck": [
        (1, 1, ["def Grothendieck : Prop"],
         "A proposition with no parameters: the statement itself."),
        (2, 2, ["[NumberField K]", "(r : ℕ)", "(q : (𝓞 K)[X])", "Matrix (Fin r) (Fin r) (𝓞 K)[X]", "q ≠ 0"],
         "For every number field `K`, every size `r`, every polynomial `q` and every `r` by `r` matrix `A` of "
         "polynomials, both with coefficients in the ring of integers of `K`, with `q` not zero:"),
        (3, 3, ["∃ p₀", "∀ p ≥ p₀", "p.Prime", "ZeroCurvature q A p"],
         "if there is a bound from which on every prime `p` satisfies the condition above for `q` and `A`,"),
        (4, 4, ["[Algebra K L]", "(a : L)", "(y : Fin r → L⟦X⟧)"],
         "then for every field `L` containing `K`, every element `a` of `L` and every `r` formal power series "
         "y_1 … y_r over `L`,"),
        (5, 5, ["let expand", "taylor a", "algebraMap (𝓞 K) L"],
         "writing `expand f` for the polynomial `f` with its coefficients taken into `L` and recentred at `a`, "
         "that is f(X + a), seen as a power series,"),
        (6, 6, ["expand q * PowerSeries.derivative", "∑ j, expand (A i j) * y j", "IsAlgebraic L[X] (y i)"],
         "if `y` solves the system q(X + a)·y_i′ = Σ_j A(X + a)_ij·y_j for every `i`, then every y_i is algebraic "
         "over the ring of polynomials `L[X]`."),
    ],
}


def read(g, A, GA):
    d, order, blocks, theorems, rng = reading.read(g, A, GA, GATE)
    quoted = {r["name"]: b for r, b in blocks}
    others = {}
    for gate in GA["first_gates"]:
        _, _, bl, _, _ = reading.read(g, A, GA, gate)
        others[gate] = (len(bl), sum(len(b.lines) for _, b in bl))
    th = next(t for t in g.theorems if t.name == THEOREM)
    return d, quoted, others, th, theorems, order


def check(d, quoted, others, th, theorems):
    got = {n: (b.path, b.line, len(b.lines), gating.digest(b.lines)) for n, b in quoted.items()}
    if got != STATEMENTS or set(READING) != set(got):
        diff = sorted(n for n in set(got) | set(STATEMENTS) if got.get(n) != STATEMENTS.get(n))
        raise ValueError(f"T45: the declarations {diff} are now {[got.get(n) for n in diff]}, STATEMENTS says "
                         f"{[STATEMENTS.get(n) for n in diff]}: the text READING reads has changed; re-read every "
                         "reading against it before recording the new text")
    for name, rows in READING.items():
        lines = quoted[name].lines
        covered = []
        for first, last, pieces, _ in rows:
            span = "\n".join(lines[first - 1:last])
            for piece in pieces:
                if piece not in span:
                    raise ValueError(f"T45: the reading of lines {first} to {last} of {name} quotes {piece!r}, "
                                     "which is not in those lines")
            covered += list(range(first, last + 1))
        if covered != list(range(1, len(lines) + 1)):
            raise ValueError(f"T45: the readings of {name} cover lines {covered}, the declaration has "
                             f"{len(lines)}: every line is to be read once, in order")
    if others != COUNTS:
        raise ValueError(f"T45: the declarations and lines quoted for the first gates are {others}, COUNTS says "
                         f"{COUNTS}")
    if (len(th.clauses), th.clauses.index("PCurvatureTheory.Grothendieck") + 1) != CITED or theorems != [THEOREM]:
        raise ValueError(f"T45: {THEOREM} has {len(th.clauses)} clauses and the gate is first under {theorems}; "
                         f"CITED says {CITED}")
    if d.statement != ["theorem grothendieck : Grothendieck"]:
        raise ValueError(f"T45: the gate now states {d.statement}; the poster says it states `Grothendieck`")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    d, quoted, others, th, theorems, order = read(g, A, GA)
    check(d, quoted, others, th, theorems)
    seen = gln.load_readings(g)
    mine = [(interpreting.key(n, a, b, t), n, a, b, t) for n, rows in READING.items() for a, b, _, t in rows]
    bad = interpreting.unread(ID, mine, seen)
    if bad:
        raise ValueError("T45: " + "; ".join(bad))
    IDS = tracing.ids(g)
    n_lines = sum(len(b.lines) for b in quoted.values())
    c = Canvas(ID, "One statement interpreted: `PCurvatureTheory.Grothendieck`, read clause by clause",
               f"`T36` to `T42` quote the text each first gate is stated in and do not say what it means. One of "
               f"the seven is small enough to read whole: the gate `{GATE}` is stated in {len(quoted)} "
               f"declarations, {n_lines} lines (`T39`). **Band 1** sets every line beside what it says in ordinary "
               "mathematical words. **Band 2** works out what the sequence of matrices is. **Band 3** sets the "
               "statement beside the conjecture it is named for. **Every reading here is this poster's own: no "
               "source read at build time says it, and neither Lean nor a mathematician has checked it. The build "
               "checks only that it is still a reading of this text. Each line's reading was read a second time "
               "against the text (`T52`).** " + gln.NOT_BUILT,
               W, f"The text: the files of `{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}; which "
               "declarations the gate is stated in: `diagrams/src/lean-gates.json`. The readings: "
               "`READING` in `diagrams/src/d_t45_reading.py`, the poster's own.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    LEAD = 19
    LW = WW * 0.56

    # ---- band 1
    y += c.heading(X0, y, f"1. The {len(quoted)} declarations, line by line: the text, and the poster's reading")
    y += c.para(X0, y, WW, f"In the order one reads them: the sequence of matrices, the condition on a prime, the "
                f"statement. `{GATE}` is the first gate under `{IDS[THEOREM]}` `{THEOREM}`, where "
                f"`PCurvatureTheory.Grothendieck` is clause {CITED[1]} of {CITED[0]}; the gate's own statement is "
                "the one line `" + d.statement[0] + "`.", 13.5, "muted") + 14
    for name in READING:
        b = quoted[name]
        c.add(lib.render_line(X0, y + 14, [(name, "mb", "@" + gln.url(b.path, b.line))], 14, "ink"))
        c.text(X0 + lib.width(name, 14, "mb") + 14, y + 14, f"`{b.kind}` · "
               + gln.at(b.path, b.line, text=f"{b.path}:{b.line}") + f" · {len(b.lines)} lines", 12.5, "muted")
        y += 26
        for first, last, pieces, text in READING[name]:
            lines = b.lines[first - 1:last]
            hr = c.para(0, 0, WW - LW - G, text, 13.5, draw=False)
            said = interpreting.second(seen, ID, interpreting.key(name, first, last, text))
            hs = c.para(0, 0, WW - LW - G, said, 12.5, draw=False) + 4 if said else 0
            h = max(len(lines) * LEAD + 8, hr + hs + 4) + 10
            gating.well(c, X0, y, LW, len(lines))
            gating.quote(c, X0 + 12, y + 16, b.path, b.line + first - 1, lines, LW - 24)
            c.para(X0 + LW + G, y + 15, WW - LW - G, text, 13.5, "ink")
            if said:
                c.para(X0 + LW + G, y + 15 + hr + 2, WW - LW - G, said, 12.5, "amber")
            y += h
        y += 16
    y += 10

    # ---- band 2 and 3
    y += c.heading(X0, y, "2. What the matrices are, and the conjecture the statement is named for")
    half = (WW - G) / 2
    cards = [
        ("What the sequence is: the poster's own algebra", "amber", [
            "Take a solution of the system q·y′ = A·y, so y′ = (A/q)·y. Differentiating again and again, the "
            "`n`-th derivative of y is some matrix Bₙ applied to y, with B₀ = 1 and Bₙ₊₁ = Bₙ′ + Bₙ·A/q.",
            "Clear the denominators: put Bₙ = Hₙ/qⁿ. Then Bₙ′ = Hₙ′/qⁿ − n·q′·Hₙ/qⁿ⁺¹, and the rule for Bₙ₊₁ becomes "
            "**Hₙ₊₁ = q·Hₙ′ − n·q′·Hₙ + Hₙ·A**, with H₀ = 1. That is `higher`, line for line.",
            "So `higher q A n` is the matrix of the `n`-th derivative on solutions, times qⁿ: **qⁿ·y⁽ⁿ⁾ = Hₙ·y**. "
            "`ZeroCurvature q A p` says H_p vanishes modulo `p`: the `p`-th derivative kills every solution "
            "modulo `p`, up to the factor q to the power `p`. For a prime `p` that is the vanishing of the "
            "p-curvature of the system.",
            "This derivation is the poster's. It is four lines of calculus and nothing checks it; the build "
            "checks only that the three terms it names are the three terms of the text.",
        ]),
        ("Beside the conjecture it is named for: the poster's reading", "blue", [
            "Grothendieck's p-curvature conjecture, as it is usually stated: a linear differential system "
            "y′ = M·y whose matrix M has rational functions over a number field as entries, and whose "
            "p-curvature vanishes for almost all primes, has a full set of solutions that are algebraic "
            "functions. This sentence is the poster's, from no source read at build time.",
            "**The text has the same shape.** M is A/q with integral coefficients; \"almost all primes\" is "
            "\"every prime from some `p₀` on\"; \"algebraic\" is `IsAlgebraic L[X]` for a formal power series.",
            "**Where the text is specific.** Vanishing is divisibility by the integer `p` of every coefficient "
            "in the ring of integers, not a condition at one prime ideal above `p`. The conclusion is about "
            "every formal power series solution, at every centre `a`, over every field `L` containing `K`, "
            "rather than about a basis of solutions.",
            "**What is not said here.** That the text is equivalent to the conjecture as a mathematician would "
            "state it. That is a mathematical judgement; this poster only lays the two side by side.",
        ]),
    ]
    h = max(c.card(0, 0, half, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in cards)
    for i, (tt, acc, bb) in enumerate(cards):
        c.card(X0 + i * (half + G), y, half, tt, bb, acc, h=h, size=13.5)
    y += h + 34

    # ---- band 3: the others
    y += c.heading(X0, y, "3. The other six: each read on a poster of its own")
    c.text(X0, y + 4, "first gate", 12.5, "muted")
    c.text(X0 + 900, y + 4, "declarations it is stated in, as `T36` to `T42` quote them", 12.5, "muted")
    c.text(X0 + 2100, y + 4, "lines", 12.5, "muted", anchor="end")
    y += 22
    top = max(v[0] for v in others.values())
    for k, (gate, (nd, nl)) in enumerate(others.items()):
        here = gate == GATE
        c.add(lib.render_line(X0, y + 13, [(gate, "mb" if here else "m", None)], 12.5, "ink"))
        gln.bar(c, X0 + 900, y + 1, max(3.0, 900 * nd / top), 15, [(nd, "amber" if here else "grey")])
        c.text(X0 + 900 + max(3.0, 900 * nd / top) + 8, y + 13, num(nd) + (" · read here" if here else
               f" · quoted in `T{36 + k}` · read in `{READ_ON[k]}`"), 12.5, "ink")
        c.text(X0 + 2100, y + 13, num(nl), 12.5, "ink", anchor="end")
        y += 24
    y += 10
    y += c.para(X0, y, WW, "A reading of this kind is written by hand and re-read by hand whenever the text "
                "changes. For three declarations that is a page, with the algebra worked out in band 2; for the "
                "others it is a poster each, one reading for a declaration or a part of one, and where the "
                "setting is the repository's own the reading says the form of a line and no more.",
                13.5, "muted") + 26

    # ---- how to read
    y += c.heading(X0, y, "4. How to read this")
    third = (WW - 2 * G) / 3
    n_pieces = sum(len(p) for rows in READING.values() for _, _, p, _ in rows)
    notes = [
        ("Whose words", "grey", [
            "The left of band 1 is quoted: the file's lines at the pinned commit, each linked. The right is the "
            "poster's: a paraphrase in mathematical English, written once by hand.",
            "Nothing in bands 1 to 3 on the right is a fact read from a source. `diagrams/TEXT.md` lists each "
            "as an interpretation.",
        ]),
        ("What guards a reading", "green", [
            f"Each reading names the lines it reads and {num(n_pieces)} pieces of Lean in all that it quotes; "
            "the build fails if a piece is not in its lines, if a line is read twice or not at all, or if a "
            "declaration's file, line, length or hash is not the one recorded.",
            "So a reading cannot outlive its text. Whether it is a true reading the build cannot tell.",
        ]),
        ("What would check it", "amber", [
            "A reading is checked by a reader who knows the mathematics, against the text on the left. A "
            "formal check would be a proof in Lean that this statement is equivalent to one a reader already "
            "trusts; the repository has other forms of the statement "
            f"(`{THEOREM}` has {CITED[0]} clauses) and this poster does not compare them.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
