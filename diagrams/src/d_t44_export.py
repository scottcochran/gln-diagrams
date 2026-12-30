"""T44 — What the export says of them: the instances and generated proofs of T43, read a second way.

T43 places an instance Lean named on an `instance` line by reading its name and the text, and puts a `_proof_n`
under its owner without saying what it proves. No Lean is built here, so Lean cannot be asked. The export can:
`lean-gates.json` records what the type of each of these declarations mentions. This poster sets that beside the
text: whether the words of an instance line are among what the instance's type mentions, and what each generated
proof's statement mentions, with what its owner's text names. The build fails if a line found by the text stops
being borne out by the export, or the counts recorded here change."""
import re

import d_t43_made as made
import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T44", "export"

W = 3000
G = 32
N_NAMES = 6             # at most this many of the project's names a proof's statement mentions are written out

# The instances Lean named under the first gates, by how their line is found: by the text exactly, by the text in
# order (T43), or by the export alone.
COUNTS = {'exactly': 33, 'in order': 7, 'by the export': 1}
# The line of each instance found by the export alone: file, line.
DIRECT = {'PadicHodge.instIsAdicCompletePadicComplexIntegers₃SpanSingletonSetCast': ('Functoriality/SmallRank/PadicHodgeTheory/PeriodRings/TiltAndAinf.lean',
                                                                            112)}
# The instance lines found; those whose every word is among what the export says the instance's type mentions.
CITED = (41, 41)
# The generated proofs under a declared owner; those whose statement mentions no declaration of the project;
# those whose statement mentions some and the owner's text names every one; those where it does not.
TOTALS = (269, 77, 31, 161)
# The first twelve characters of the sha256 of each gate's proof rows (name, mentions, the project's, those named).
GATES = {'ArtinAllFields.EF.heads': 'a13a1646177a',
 'ArthurParameters.ramanujan_conjecture_arthur_form': 'fac2e51dde92',
 'ArthurParameters.generic_tempered_of_iwahori_fixed': 'fd5e7a9d8518',
 'PCurvatureTheory.grothendieck': 'e3b0c44298fc',
 'MainClauses.ArithmeticGeometry.Ring.monodromy': 'eeb45d7f8532',
 'GaussianFoundations.Points.main': 'dca428f3efec',
 'AbelianMotives.shtukas': '9e6491048d0c'}


def cap(w):
    return w[:1].upper() + w[1:]


def read(g, A, GA):
    bands = made.read(g, A, GA)
    insts, proofs = {}, []
    for gate, rows in bands:
        tree = {r["name"] for r in GA["gates"][gate]["tree"]}
        mine = []
        for r, kind, owner, path, line in rows:
            if kind == "instance" and owner not in insts:
                said = {cap(x.split(".")[-1]) for x in r["mentions"]}
                space = owner.rpartition(".")[0]
                tier = gln.find_instance(owner)[0] if line else None
                if not line:                               # no line by the text: ask the export
                    rest = owner.rpartition(".")[2][4:]
                    cands = []
                    for p, i, ln, words in gln.instance_lines(owner):
                        need = [w for w, optional in words if not optional]
                        if need and rest.startswith(need[0]) and all(w in said for w in need):
                            cands.append((p, i))
                    if len(cands) == 1:
                        path, line, tier = cands[0][0], cands[0][1], "by the export"
                words, ok = [], []
                if line:
                    text = gln.source(path).split("\n")[line - 1]
                    words = [w for w, optional in gln.instance_words(text, space) if not (optional and len(w) == 1)]
                    ok = [w for w in words if w in said]
                insts[owner] = (tier, path, line, len(words), len(ok), len(r["mentions"]))
            if kind == "proof":
                text = "\n".join(gln.read_block(path, owner).lines)
                proj = [x for x in r["mentions"] if x in tree]
                named = [x for x in proj if gating.word(x).search(text)]
                mine.append((r, owner, path, proj, named))
        proofs.append((gate, mine))
    return insts, proofs


def facts(insts, proofs):
    counts = {}
    for tier, *_ in insts.values():
        counts[tier or "not found"] = counts.get(tier or "not found", 0) + 1
    order = ["exactly", "in order", "by the export", "not found"]
    counts = {k: counts[k] for k in order if k in counts}
    direct = {k: (v[1], v[2]) for k, v in sorted(insts.items()) if v[0] == "by the export"}
    found = [v for v in insts.values() if v[2]]
    cited = (len(found), sum(1 for v in found if v[3] == v[4]))
    every = [x for _, rows in proofs for x in rows]
    totals = (len(every), sum(1 for x in every if not x[3]),
              sum(1 for x in every if x[3] and len(x[3]) == len(x[4])),
              sum(1 for x in every if len(x[3]) != len(x[4])))
    digests = {gate: gating.digest([f"{r['name']} {len(r['mentions'])} {' '.join(proj)} | {' '.join(named)}"
                                    for r, _, _, proj, named in rows]) for gate, rows in proofs}
    return counts, direct, cited, totals, digests


def check(insts, proofs):
    counts, direct, cited, totals, digests = facts(insts, proofs)
    for name, got, want in (("COUNTS", counts, COUNTS), ("DIRECT", direct, DIRECT), ("CITED", cited, CITED),
                            ("TOTALS", totals, TOTALS), ("GATES", digests, GATES)):
        if got != want:
            raise ValueError(f"T44: the sources give {got}, {name} says {want}: re-read the poster")
    if cited[0] != cited[1]:
        raise ValueError(f"T44: {cited[0] - cited[1]} instance lines have a word the export does not say the "
                         "instance's type mentions; band 1 says the export bears out every line found")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    insts, proofs = read(g, A, GA)
    check(insts, proofs)
    counts, direct, cited, totals, _ = facts(insts, proofs)
    IDS = tracing.ids(g)
    c = Canvas(ID, f"What the export says of them: the {len(insts)} instances Lean named and the {num(totals[0])} "
               "generated proofs of T43, read a second way",
               "`T43` finds an instance's line by its name and the text, and leaves open whether a match is right "
               "and what a `_proof_n` proves. Lean could say; no Lean is built here. The export is the other "
               "source: for each of these declarations it records what its type mentions. **Band 1** sets the "
               "words of each instance line beside what the instance's type mentions, and finds by it the one "
               "instance the text rules miss. **Band 2** says what each generated proof's statement mentions and "
               "how much of that its owner's text names. **Neither is Lean's answer: a line whose words the export "
               "bears out is consistent with the instance, and a proof's mentions are not the place in the text "
               "it comes from.** " + gln.NOT_BUILT,
               W, "What a type mentions: `diagrams/src/lean-gates.json` (`mentions` of each declaration needed "
               "to state a first gate), read from the export by `tools/lean-deps/gates.py`. Lines and owners: the "
               f"files of `{gln.REPO}` at {gln.short(g.commit)}, {gln.LEXICAL}, as in `T43`.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    S = 12

    # ---- band 1: the instances
    y += c.heading(X0, y, f"1. The {len(insts)} instances: the line, and whether the export bears it out")
    y += c.para(X0, y, WW, "A line is borne out when every word of its type that is not a variable is the last "
                "part of a declaration the export says the instance's type mentions. "
                + "; ".join(f"**{v} {k}**" for k, v in counts.items())
                + f". Of the {cited[0]} lines, the export bears out {cited[1]}.", 13.5, "muted") + 22
    NW, TW, LW = 760, 150, 1500
    for x, lab in ((X0, "instance"), (X0 + NW, "found"), (X0 + NW + TW, "the line"),
                   (X0 + NW + TW + LW, "words borne out"), (X0 + NW + TW + LW + 190, "its type mentions")):
        c.text(x, y + 4, lab, 12.5, "muted")
    y += 22
    for name, (tier, path, line, n_words, n_ok, n_ment) in insts.items():
        acc = {"exactly": "ink", "in order": "amber", "by the export": "green"}.get(tier, "muted")
        c.add(lib.render_line(X0, y + 12, [(gln.fit(name, NW - 16, S), "m", None)], S, "ink"))
        c.text(X0 + NW, y + 12, tier or "not found", 12.5, acc)
        if line:
            text = gln.source(path).split("\n")[line - 1].strip()
            c.add(lib.render_line(X0 + NW + TW, y + 12, [(gln.fit(text, LW - 330, S), "m",
                                                          "@" + gln.url(path, line))], S, "ink"))
            c.text(X0 + NW + TW + LW - 20, y + 12, f"{path.split('/')[-1]}:{line}", 11.5, "muted", anchor="end")
            c.text(X0 + NW + TW + LW, y + 12, f"{n_ok} of {n_words}", 12.5, "ink")
        c.text(X0 + NW + TW + LW + 190, y + 12, f"{n_ment} declarations", 12.5, "muted")
        y += 20
    y += 30

    # ---- band 2: the proofs
    y += c.heading(X0, y, f"2. The {num(totals[0])} generated proofs under a declared owner: what each statement "
                   "mentions")
    y += c.para(X0, y, WW, f"For each `_proof_n`: how many declarations its statement mentions, and the ones of "
                "the project among them (those needed to state the gate), by their last part. A name in **bold** "
                f"is one the owner's text names; a grey one is not named there. **{num(totals[1])}** mention the "
                f"library alone; **{num(totals[2])}** mention declarations of the project that the owner's text "
                f"names, every one; **{num(totals[3])}** mention some it does not name. Proofs under an instance "
                "Lean named are left out: only one line of such an instance is read.", 13.5, "muted") + 22
    cw = (WW - 2 * G) / 3
    PW = 470
    for gate, rows in proofs:
        if not rows:
            continue
        theorems = [t for t, tr in A["traces"].items()
                    if [x["name"] for x in tr["gates"]["chain"] if not x["name"].startswith(gln.NS + ".")][0] == gate]
        c.text(X0, y + 4, f"**{gate}** · first gate under " + " ".join(f"`{IDS[t]}`" for t in theorems[:6])
               + (f" and {len(theorems) - 6} more" if len(theorems) > 6 else "") + f" · {len(rows)} proofs", 13.5,
               "ink")
        y += 24
        per = (len(rows) + 2) // 3
        for i, (r, owner, path, proj, named) in enumerate(rows):
            col, row = divmod(i, per)
            x, ry = X0 + col * (cw + G), y + row * 18 + 12
            bl = gln.read_block(path, owner)
            c.add(lib.render_line(x, ry, [(gln.fit(r["name"], PW - 14, 11.5), "m", "@" + gln.url(bl.path, bl.line))],
                                  11.5, "ink"))
            segs, used = [(f"{len(r['mentions'])}", "r", None)], lib.width(f"{len(r['mentions'])}", 11.5, "r")
            for k, nm in enumerate(proj[:N_NAMES]):
                word = ("  " if k == 0 else " ") + nm.split(".")[-1]
                wd = lib.width(word, 11.5, "m")
                if used + wd > cw - PW - 40:
                    break
                segs.append((word, "mb" if nm in named else "m", None))
                used += wd
            shown = len(segs) - 1
            if len(proj) > shown:
                segs.append((f" +{len(proj) - shown}", "r", None))
            c.add(lib.render_line(x + PW, ry, segs, 11.5, "muted"))
        y += per * 18 + 22
    y += 10

    # ---- how to read
    y += c.heading(X0, y, "3. How to read these")
    third = (WW - 2 * G) / 3
    ex = next(iter(direct.items()), None)
    notes = [
        ("A second reading, not a proof", "grey", [
            "The export is what Lean wrote out after it elaborated the sources; `tools/lean-deps` reads which "
            "constants each term mentions and nothing else. That a line's words are among an instance's "
            "mentions is necessary for the line to be that instance, not sufficient.",
            "What would settle it is Lean elaborating the file, which this repository does not do "
            "(`CLAUDE.md`, rule 5).",
        ]),
        ("The instance the text missed", "green", [
            (f"`{ex[0].split('.')[-1]}` is on no line by `T43`'s rules: its name orders the words as the class "
             "takes its arguments, not as the line writes them. Among the lines with no name in its namespace "
             "that begin with its class, **one** has every word among what its type mentions: "
             + gln.at(ex[1][0], ex[1][1], text=f"{ex[1][0].split('/')[-1]}:{ex[1][1]}") + ".")
            if ex else "Every instance is found by the text.",
            f"With it, all {len(insts)} instances have a line."
            if "not found" not in counts else f"{counts['not found']} instances still have no line.",
        ]),
        ("What a proof's mentions are", "amber", [
            "A `_proof_n` is a fact Lean needed while elaborating its owner and proved on the side. Its "
            "statement's mentions say what that fact is about; **they do not say which words of the owner's text "
            "gave rise to it**, and the poster does not guess.",
            f"That {num(totals[3])} of {num(totals[0])} mention a declaration the owner's text does not name is "
            "a count of how much of a statement Lean fills in beyond the text: fields reached through a "
            "structure, instances, earlier proofs.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
