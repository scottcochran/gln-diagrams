"""T52 — The readings read a second time: what a second reader says of each reading of T45 to T51.

T45 to T51 set every line of the text the seven first gates are stated in beside a reading written by hand, and
the build can only tell that a reading still sits beside the text it was written for. Here each reading has been
read a second time against its lines, by a reader who did not write it, and the answer is kept in
`readings-checked.json` under the hash of the reading: `agrees`, `limited` (true as far as it goes) or
`corrected` (found wrong, rewritten, and agreed with as it now stands). The poster counts the answers and sets
out every one that is not plain agreement, in the second reader's words.

The second reader is named in the file. It is not a mathematician, and two readings that agree are not a proof
that either is right: the poster says so."""
import importlib

import d_t45_reading as t45
import gln
import interpreting
import lib
from gln import num
from lib import Canvas

ID, SLUG = "T52", "checked"
W = 3000
G = 32

# What readings-checked.json says, for each poster: readings and cards read, and of them agreed with, true as
# far as they go, rewritten. A change means the readings were read again: re-read band 2 against the file.
COUNTS = {'T45': (11, 11, 0, 0), 'T46': (192, 189, 0, 3), 'T47': (64, 63, 0, 1), 'T48': (22, 22, 0, 0),
          'T49': (81, 79, 0, 2), 'T50': (130, 118, 0, 12), 'T51': (212, 206, 0, 6)}
TOTALS = (712, 688, 0, 24)

ACC = {"agrees": "green", "limited": "amber", "corrected": "red"}


def read(g):
    seen = gln.load_readings(g)
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    posters = []
    d, quoted, *_ = t45.read(g, A, GA)
    rows = [(interpreting.key(n, a, b, t), n, a, b, quoted[n].path, quoted[n].line)
            for n, rs in t45.READING.items() for a, b, _, t in rs]
    posters.append(("T45", t45.GATE, rows))
    for ident, mod in interpreting.MODULES.items():
        m = importlib.import_module(mod)
        _, _, _, texts = interpreting.read(g, A, GA, m.GATE)
        rows = [(k, n, a, b, *(texts[n][:2] if n in texts else (None, None)))
                for k, n, a, b, _ in interpreting.own(m)]
        posters.append((ident, m.GATE, rows))
    return seen, posters


def check(seen, posters):
    bad = []
    if tuple(seen["verdicts"]) != tuple(ACC):
        bad.append(f"the verdicts are {seen['verdicts']}, the poster draws {list(ACC)}")
    counts = {}
    for ident, _, rows in posters:
        bad += interpreting.unread(ident, [(k, n, a, b, None) for k, n, a, b, _, _ in rows], seen)
        v = [seen["posters"][ident][k][1] for k, *_ in rows if k in seen["posters"].get(ident, {})]
        counts[ident] = (len(rows),) + tuple(v.count(w) for w in ACC)
    if set(seen["posters"]) != set(counts):
        bad.append(f"readings-checked.json has posters {sorted(seen['posters'])}, read here: {sorted(counts)}")
    totals = tuple(sum(c[i] for c in counts.values()) for i in range(4))
    if counts != COUNTS or totals != TOTALS:
        bad.append(f"the readings read and the second reader's answers are {counts}, in all {totals}; COUNTS "
                   f"says {COUNTS}, TOTALS {TOTALS}: re-read band 2 against src/readings-checked.json")
    if bad:
        raise ValueError("T52: " + "; ".join(bad[:6]) + (f"; and {len(bad) - 6} more" if len(bad) > 6 else ""))


def build():
    g = gln.load()
    seen, posters = read(g)
    check(seen, posters)
    n_all, n_ok, n_lim, n_cor = TOTALS
    c = Canvas(ID, f"The readings read a second time: {num(n_all)} readings, each against its lines",
               f"`T45` to `T51` set the text the seven first gates are stated in beside {num(n_all)} readings "
               "and summary cards written by hand. Each has now been read a second time against the lines it "
               "reads, by a reader that did not write it. **Band 1** counts what that reader said, poster by "
               f"poster. **Band 2** sets out the {num(n_lim + n_cor)} it did not simply agree with, in its own "
               "words. **The second reader is not a mathematician and is not Lean: that two readings agree does "
               "not make either true.** " + gln.NOT_BUILT,
               W, "The readings: `READING` and `SUMMARY` in the modules of `T45` to `T51`, the posters' own. The "
               "second reading: `diagrams/src/readings-checked.json`, written by `tools/check-readings.py` from "
               f"the answers of {seen['by']}, of the text of `{gln.REPO}` at {gln.short(g.commit)}.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y

    # ---- band 1: counts
    y += c.heading(X0, y, "1. What the second reader said, poster by poster")
    y += c.para(X0, y, WW, "A row is a poster. The bar is its readings and cards, in the three answers: "
                "**agrees**, the reading says what the lines say; **limited**, nothing in it is false but it "
                "leaves out something the lines say, or says only their form; **corrected**, the second reader "
                "found the first reading wrong, or leaving out something that could be said, it was rewritten, and "
                "the second reader agrees "
                "with the reading as it now stands.", 13.5, "muted") + 16
    NW, BW = 760, WW - 760 - 560
    top = max(r[0] for r in COUNTS.values())
    for ident, gate, rows in posters:
        n, ok, lim, cor = COUNTS[ident]
        c.text(X0, y + 17, f"`{ident}`  `{gate}`", 13.5, "ink")
        x = X0 + NW
        for v, k in zip(ACC, (ok, lim, cor)):
            w = BW * k / top
            if k:
                c.rect(x, y + 3, w, 20, ACC[v], rx=3, sw=1.2)
            x += w
        c.text(x + 12, y + 17, f"**{num(n)}** · {num(ok)} agreed with · {num(lim)} limited · {num(cor)} "
               "corrected", 13, "muted")
        y += 32
    y += 4
    c.text(X0, y + 17, f"**In all {num(n_all)}: {num(n_ok)} agreed with, {num(n_lim)} limited, {num(n_cor)} "
           "corrected.**", 13.5, "ink")
    y += 30
    c.legend(X0, y, [("box", a, v) for v, a in ACC.items()], title="The second reader's answer")
    y = c.ymax + 34

    # ---- band 2: every answer that is not plain agreement
    y += c.heading(X0, y, f"2. The {num(n_lim + n_cor)} readings the second reader did not simply agree with")
    y += c.para(X0, y, WW, "In the posters' order. On the left the poster, the declaration and the lines read "
                "(linked to the file); on the right the second reader's note, **in its words, not the "
                "poster's**. The reading itself is on the poster named, with the same note under it. For a "
                "corrected reading the note says what was wrong with the first one; what stands on the poster "
                "is the rewritten one. A `#` and a number in a note is the place of another reading in the list the "
                "reader was given.", 13.5, "muted") + 14
    LW = WW * 0.40
    RW = WW - LW - G
    for ident, gate, rows in posters:
        for k, name, a, b, path, line in rows:
            _, verdict, note = seen["posters"][ident][k]
            if verdict == "agrees":
                continue
            if path:
                where = (gln.at(path, line + a - 1, text=gln.fit(name, LW - 330, 13))
                         + (f" · line {a}" if a == b else f" · lines {a} to {b}"))
            else:
                where = name
            h = c.para(0, 0, RW, note, 13, draw=False)
            c.pill(X0, y + 3, verdict, ACC[verdict], size=11.5)
            c.text(X0 + 92, y + 16, f"`{ident}` · " + where, 13, "ink")
            c.para(X0 + LW + G, y + 2, RW, note, 13, "ink")
            y += max(h, 22) + 10
    y += 20

    # ---- band 3: how to read
    y += c.heading(X0, y, "3. How to read this")
    third = (WW - 2 * G) / 3
    notes = [
        ("Who read", "grey", [
            f"The second reader was {seen['by']}. It was given each reading under the lines it reads and the "
            "checkout to open, and was told to assume nothing about the reading being right.",
            "Its answers were recorded by `tools/check-readings.py`, one for every reading; the notes of band "
            "2 are its words. A reading it found wrong, or true but leaving something out that could be said, "
            "was rewritten and put to the same run again; it is recorded as corrected only once that run "
            "agreed with the new text. `limited` is kept for a reading left as it is with what it leaves out "
            "noted.",
        ]),
        ("What the build guards", "green", [
            "An answer is kept under a hash of the declaration's name, the lines read and the words of the "
            "reading. A reading written or changed since has no answer, and the build of its poster and of "
            "this one fails until it is read again; an answer to a reading that is gone fails the same way.",
            "The file is pinned by `READINGS_SHA256`, and records the commit whose text was read.",
        ]),
        ("What this is not", "amber", [
            "The second reader knows the mathematics as the first does: from text, not from having proved "
            "anything. **The first readings were written with the same language model**, so the two are "
            "independent in what they were shown, not in what they know: the second can share the first's "
            "mistakes. A mathematician's reading of these posters is still not done, and nothing here is "
            "checked by Lean.",
            "Names of the library are not opened by either reading; `T53` quotes what the library says of them. "
            "Where the text builds its own setting (`T50`, `T51`), agreement is about the form of the lines.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
