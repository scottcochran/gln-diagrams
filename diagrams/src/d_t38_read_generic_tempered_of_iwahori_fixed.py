"""T38 — The definitions read: what `ArthurParameters.generic_tempered_of_iwahori_fixed` is stated in, quoted.

What this module records is what `diagrams/src/lean-gates.json` and the files say for the gate;
`reading.build` compares it with them in both directions, then draws. The drawing and its checks are in
`reading.py`; `tools/lean-deps/record-readings.py` wrote this module."""
import reading

ID = "T38"
GATE = "ArthurParameters.generic_tempered_of_iwahori_fixed"
SLUG = reading.slug(GATE)

# what it takes to state the gate: the project's declarations, the library's, the steps
UNDER = (57, 6080, 23)
# the project's declarations a file declares under their own name; all of them
PLACED = (29, 57)
# each declaration quoted: its file, its line, its lines, sha256[:12] of its text
STATEMENTS = {'ArthurParameters.GenericIwahoriTemperedness': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 55,
                                                 2, 'dc2d96893212'),
 'ArthurParameters.Split.Ramanujan': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 48, 6,
                                      '2088139be731'),
 'ArthurParameters.Split.place': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 45, 4,
                                  '43aed2bfc326'),
 'ArthurParameters.Split.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 34, 1,
                                        '7d4b11687deb'),
 'ArthurParameters.Split.Space': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 54, 1,
                                  '620711c24cea'),
 'ArthurParameters.Split.integral': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 58, 2,
                                     'e6b75bf0b840'),
 'ArthurParameters.Split.rational': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 51, 1,
                                     'bdcca9592d1a'),
 'ArthurParameters.Split.points': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 32, 1,
                                   '3b02c0a7c2b4'),
 'ArthurParameters.Split.torus': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 29, 1,
                                  '36b1a1e373c8'),
 'ArthurParameters.Chevalley.Ramanujan': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 41, 6,
                                          '1a86ceba7142'),
 'ArthurParameters.Chevalley.place': ('GaussianModel/ArthurParameters/Statement.lean', 37, 3, '8766e9873b7b'),
 'ArthurParameters.matrixAt': ('GaussianModel/ArthurParameters/Statement.lean', 18, 7, '93d3d5a9cb3c'),
 'ArthurParameters.adeleAt': ('GaussianModel/ArthurParameters/Statement.lean', 12, 5, 'de4b5e4c3961'),
 'ArthurParameters.Chevalley.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Group.lean', 39, 2,
                                            '248ae19cb853'),
 'ArthurParameters.Chevalley.Space': ('GaussianModel/ArthurParameters/Statement.lean', 45, 1, '620711c24cea'),
 'ArthurParameters.Chevalley.integral': ('GaussianModel/ArthurParameters/Statement.lean', 49, 2,
                                         'e6b75bf0b840'),
 'ArthurParameters.Chevalley.rational': ('GaussianModel/ArthurParameters/Statement.lean', 42, 1,
                                         'bdcca9592d1a'),
 'ArthurParameters.Chevalley.points': ('GaussianModel/ArthurParameters/Statement/Group.lean', 34, 1,
                                       '1397f728d389'),
 'ArthurParameters.Chevalley.exp': ('GaussianModel/ArthurParameters/Statement/Group.lean', 28, 2,
                                    '3f3f856c90e5'),
 'ArthurParameters.Unitary.IsGeneric': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 32, 4,
                                        '111438f0926d'),
 'ArthurParameters.Unitary.IsSmooth': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 23, 1,
                                       '6600af5bd6ee'),
 'ArthurParameters.Unitary.IsTempered': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 21, 1,
                                         'e87b9887d2ea'),
 'ArthurParameters.Unitary.HasIwahoriVector': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 29, 2,
                                               'acd5a647854f'),
 'ArthurParameters.Unitary.IsWeaklyIn': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 17, 3,
                                         'e60d7c2ab5d3'),
 'ArthurParameters.Unitary.IsIrreducible': ('GaussianModel/ArthurParameters/Statement/Ramified.lean', 15, 1,
                                            'a0081ffc9c29'),
 'ArthurParameters.Split': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 15, 10, '4e1c787fea54'),
 'ArthurParameters.Chevalley': ('GaussianModel/ArthurParameters/Statement/Group.lean', 15, 10, '6041eb62c139'),
 'ArthurParameters.Datum': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 11, 3, '380804d5a2dd'),
 'ArthurParameters.Cartan': ('GaussianModel/ArthurParameters/Statement/Group.lean', 9, 3, '82358d66e59f')}
# the library's part by the first part of the name: the largest
TOPS = [('Real', 214), ('NumberField', 211), ('MeasureTheory', 198), ('UniformSpace', 162), ('Complex', 141),
 ('Rat', 135), ('WithZero', 130), ('Filter', 124), ('IsDedekindDomain', 118), ('Function', 117), ('Int', 109),
 ('Set', 104)]
# the library's declarations the project's refer to directly; the three most referred to
CITED = (328, [('DecidableEq', 47), ('Fintype', 47), ('CommSemiring.toSemiring', 39)])


def build():
    return reading.build(ID, GATE, dict(UNDER=UNDER, PLACED=PLACED, STATEMENTS=STATEMENTS, TOPS=TOPS, CITED=CITED))
