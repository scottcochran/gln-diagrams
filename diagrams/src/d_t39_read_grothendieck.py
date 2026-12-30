"""T39 — The definitions read: what `PCurvatureTheory.grothendieck` is stated in, quoted.

What this module records is what `diagrams/src/lean-gates.json` and the files say for the gate;
`reading.build` compares it with them in both directions, then draws. The drawing and its checks are in
`reading.py`; `tools/lean-deps/record-readings.py` wrote this module."""
import reading

ID = "T39"
GATE = "PCurvatureTheory.grothendieck"
SLUG = reading.slug(GATE)

# what it takes to state the gate: the project's declarations, the library's, the steps
UNDER = (5, 1961, 15)
# the project's declarations a file declares under their own name; all of them
PLACED = (3, 5)
# each declaration quoted: its file, its line, its lines, sha256[:12] of its text
STATEMENTS = {'PCurvatureTheory.Grothendieck': ('PCurvature/Statement.lean', 10, 6, '4c9cc145d56d'),
 'PCurvatureTheory.ZeroCurvature': ('PCurvature/Statement/Curvature.lean', 12, 2, '332564dc3606'),
 'PCurvatureTheory.higher': ('PCurvature/Statement/Curvature.lean', 8, 3, 'efbf7d986acc')}
# the library's part by the first part of the name: the largest
TOPS = [('Polynomial', 109), ('Int', 88), ('Nat', 86), ('List', 85), ('MvPowerSeries', 76), ('AddMonoidAlgebra', 71),
 ('Multiset', 68), ('Finsupp', 53), ('NumberField', 44), ('Pi', 35), ('Ring', 29), ('Finset', 24)]
# the library's declarations the project's refer to directly; the three most referred to
CITED = (108, [('Nat', 5), ('CommRing.toCommSemiring', 4), ('CommSemiring.toSemiring', 4)])


def build():
    return reading.build(ID, GATE, dict(UNDER=UNDER, PLACED=PLACED, STATEMENTS=STATEMENTS, TOPS=TOPS, CITED=CITED))
