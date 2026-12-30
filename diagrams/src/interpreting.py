"""The statements interpreted: what the six posters T46 to T51 share.

T45 reads one first gate, `PCurvatureTheory.grothendieck`, line by line. Each of these posters does the same for
one of the other six: every declaration T36 to T42 quote for the gate is set beside what it says in ordinary
mathematical words, in the order of T35's outline, with the gate's own statement first.

The readings are a module's own words (`READING`): no source read at build time says them and no Lean checks
them. What the build checks is that they are still readings of this text. A module records, for the gate and for
each declaration it reads, the file, line, length and hash of the text (`STATEMENTS`); each reading names the
lines it reads and quotes pieces of Lean that must occur in them; every line is read once, in order. A
declaration another of these posters already reads is named in `READ_IN` and must have the same text there."""
import importlib

import gating
import gln
import lib
import reading
import tracing
from gln import num
from lib import Canvas

W = 3000
G = 32
LEAD = 19
MODULES = {"T46": "d_t46_meant_heads", "T47": "d_t47_meant_arthur", "T48": "d_t48_meant_generic",
           "T49": "d_t49_meant_monodromy", "T50": "d_t50_meant_points", "T51": "d_t51_meant_shtukas"}
QUOTED = {"T46": "T36", "T47": "T37", "T48": "T38", "T49": "T40", "T50": "T41", "T51": "T42"}


def read(g, A, GA, gate):
    """The gate's statement and the declarations T36 to T42 quote for it, in the outline's order."""
    d, order, blocks, theorems, rng = reading.read(g, A, GA, gate)
    texts = {gate: (d.path, d.line, list(d.statement))}
    for r, b in blocks:
        texts[r["name"]] = (b.path, b.line, list(b.lines))
    return d, blocks, theorems, texts


def recorded(texts):
    return {n: (p, ln, len(ls), gating.digest(ls)) for n, (p, ln, ls) in texts.items()}


def problems(m, texts):
    """Every way the module's record and readings differ from the text, as sentences; none if they agree."""
    out = []
    got = recorded(texts)
    own = {n: v for n, v in got.items() if n not in m.READ_IN}
    if own != m.STATEMENTS:
        diff = sorted(n for n in set(own) | set(m.STATEMENTS) if own.get(n) != m.STATEMENTS.get(n))
        out.append(f"the declarations {diff} are now {[own.get(n) for n in diff]}, STATEMENTS says "
                   f"{[m.STATEMENTS.get(n) for n in diff]}: the text READING reads has changed; re-read every "
                   "reading of them against it before recording the new text")
    if set(m.READING) != set(m.STATEMENTS):
        out.append(f"READING and STATEMENTS differ on {sorted(set(m.READING) ^ set(m.STATEMENTS))}")
    for name, ident in m.READ_IN.items():
        other = importlib.import_module(MODULES[ident])
        if name not in got or other.STATEMENTS.get(name) != got.get(name) or name not in other.READING:
            out.append(f"READ_IN says {name} is read in {ident}; there it is {other.STATEMENTS.get(name)}, here "
                       f"{got.get(name)}")
    for name, rows in m.READING.items():
        if name not in texts:
            continue
        lines = texts[name][2]
        covered = []
        for first, last, pieces, text in rows:
            span = "\n".join(lines[first - 1:last])
            if not pieces or not text.strip():
                out.append(f"the reading of lines {first} to {last} of {name} quotes nothing or says nothing")
            for piece in pieces:
                if piece not in span:
                    out.append(f"the reading of lines {first} to {last} of {name} quotes {piece!r}, which is not "
                               "in those lines")
            covered += list(range(first, last + 1))
        if covered != list(range(1, len(lines) + 1)):
            out.append(f"the readings of {name} cover lines {covered}, the declaration has {len(lines)}: every "
                       "line is to be read once, in order")
    counts = (len(texts) - 1, sum(len(ls) for n, (_, _, ls) in texts.items() if n != m.GATE), len(m.READ_IN),
              sum(len(r) for r in m.READING.values()))
    if counts != m.COUNTS:
        out.append(f"the declarations quoted, their lines, those read in another poster and the readings are "
                   f"{counts}, COUNTS says {m.COUNTS}")
    return out


def build(m):
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    d, blocks, theorems, texts = read(g, A, GA, m.GATE)
    bad = problems(m, texts)
    if bad:
        raise ValueError(f"{m.ID}: " + "; ".join(bad[:6]) + (f"; and {len(bad) - 6} more" if len(bad) > 6 else ""))
    IDS = tracing.ids(g)
    last = m.GATE.split(".")[-1]
    n_decl, n_lines, n_else, n_read = m.COUNTS
    n_pieces = sum(len(p) for rows in m.READING.values() for _, _, p, _ in rows)
    quoted = QUOTED[m.ID]
    c = Canvas(m.ID, f"A statement interpreted: `{last}`, its {num(n_decl)} declarations each beside a reading",
               f"`{quoted}` quotes the text the gate `{m.GATE}` is stated in and does not say what it means. Here "
               f"each of those {num(n_decl)} declarations, {num(n_lines)} lines, is set beside what it says in "
               "ordinary mathematical words, as `T45` does for the smallest of the seven. **Band 1** is the "
               "statement and what the poster takes it to say. **Band 2** is every declaration, in the order of "
               "`T35`'s outline. **Every reading here is this poster's own: no source read at build time says "
               "it, and neither Lean nor a mathematician has checked it. The build checks only that it is still "
               "a reading of this text.** " + gln.NOT_BUILT,
               W, f"The text: the files of `{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}; which "
               "declarations the gate is stated in: `diagrams/src/lean-gates.json`. The readings: `READING` in "
               f"`diagrams/src/{MODULES[m.ID]}.py`, the poster's own.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    LW = WW * 0.56
    RW = WW - LW - G

    def rows(name, path, line, lines, y):
        for first, last_, pieces, text in m.READING[name]:
            part = lines[first - 1:last_]
            hr = c.para(0, 0, RW, text, 13.5, draw=False)
            h = max(len(part) * LEAD + 8, hr + 4) + 10
            gating.well(c, X0, y, LW, len(part))
            gating.quote(c, X0 + 12, y + 16, path, line + first - 1, part, LW - 24)
            c.para(X0 + LW + G, y + 15, RW, text, 13.5, "ink")
            y += h
        return y

    # ---- band 1: the gate
    y += c.heading(X0, y, "1. The statement, and what the poster takes it to say")
    who = " ".join(f"`{IDS[t]}`" for t in theorems[:8]) + (f" and {len(theorems) - 8} more"
                                                           if len(theorems) > 8 else "")
    y += c.para(X0, y, WW, f"`{m.GATE}` is the first gate under {len(theorems)} "
                + ("theorem" if len(theorems) == 1 else "theorems") + f" of `Results` ({who}). Its own statement, "
                "and the poster's reading of it:", 13.5, "muted") + 12
    y = rows(m.GATE, d.path, d.line, list(d.statement), y) + 12
    n = len(m.SUMMARY)
    cw = (WW - (n - 1) * G) / n
    h = max(c.card(0, 0, cw, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in m.SUMMARY)
    for i, (tt, acc, bb) in enumerate(m.SUMMARY):
        c.card(X0 + i * (cw + G), y, cw, tt, bb, acc, h=h, size=13.5)
    y += h + 34

    # ---- band 2: the declarations
    y += c.heading(X0, y, f"2. The {num(n_decl)} declarations: the text, and the poster's reading")
    y += c.para(X0, y, WW, "A declaration comes after the one it hangs under in the outline; the step is how many "
                "references it is from the gate. On the left, the file's lines; on the right, the reading of "
                "those lines. A line too long for the column is cut and ends ` …`: the reading is of the whole "
                "line." + (f" {num(n_else)} declarations are read on another of these posters and are only named "
                           "here." if n_else else ""), 13.5, "muted") + 14
    for r, b in blocks:
        name = r["name"]
        c.add(lib.render_line(X0, y + 14, [(gln.fit(name, LW - 40, 14), "mb", "@" + gln.url(b.path, b.line))], 14,
                              "ink"))
        meta = (f"`{b.kind}` · step {r['step']} · " + gln.at(b.path, b.line, text=f"{b.path}:{b.line}")
                + f" · {len(b.lines)} " + ("line" if len(b.lines) == 1 else "lines"))
        if name in m.READ_IN:
            c.text(X0 + LW + G, y + 14, meta + f" · **read in `{m.READ_IN[name]}`**", 12.5, "muted")
            y += 28
            continue
        c.text(X0 + LW + G, y + 14, meta, 12.5, "muted")
        y += 24
        y = rows(name, b.path, b.line, b.lines, y) + 12
    y += 16

    # ---- band 3: how to read
    y += c.heading(X0, y, "3. How to read this")
    third = (WW - 2 * G) / 3
    notes = [
        ("Whose words", "grey", [
            "The left of bands 1 and 2 is quoted: the file's lines at the pinned commit, each linked. The right "
            "is the poster's: a paraphrase in mathematical English, written once by hand, one declaration at a "
            "time.",
            "Nothing on the right is a fact read from a source, and the cards of band 1 are the poster's too. "
            "`diagrams/TEXT.md` lists them as interpretations.",
        ]),
        ("What guards a reading", "green", [
            f"The {num(n_read)} readings name the lines they read and quote {num(n_pieces)} pieces of Lean in "
            "all; the build fails if a piece is not in its lines, if a line is read twice or not at all, or if "
            "a declaration's file, line, length or hash is not the one recorded.",
            "So a reading cannot outlive its text. Whether it is a true reading the build cannot tell.",
        ]),
        ("What a reading leaves out", "amber", [
            "A reading says what the lines say given the names they use. Variables and notation in force in the "
            "file are not part of what is quoted; a field of a structure may name a declaration that is not "
            "needed to state the gate, and then only its name is read. Proofs inside a definition are named as "
            "proofs and not followed.",
            "A reading is checked by a reader who knows the mathematics, against the text on the left. None "
            "has done so.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
