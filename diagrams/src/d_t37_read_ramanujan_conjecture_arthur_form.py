"""T37 — The definitions read: what `ArthurParameters.ramanujan_conjecture_arthur_form` is stated in, quoted.

What this module records is what `diagrams/src/lean-gates.json` and the files say for the gate;
`reading.build` compares it with them in both directions, then draws. The drawing and its checks are in
`reading.py`; `tools/lean-deps/record-readings.py` wrote this module."""
import reading

ID = "T37"
GATE = "ArthurParameters.ramanujan_conjecture_arthur_form"
SLUG = reading.slug(GATE)

# what it takes to state the gate: the project's declarations, the library's, the steps
UNDER = (66, 5869, 17)
# the project's declarations a file declares under their own name; all of them
PLACED = (31, 66)
# each declaration quoted: its file, its line, its lines, sha256[:12] of its text
STATEMENTS = {'ArthurParameters.ArthurRamanujanSplitReductive': ('GaussianModel/ArthurParameters/Statement/Reductive.lean',
                                                    83, 2, '9c7d30ce5fe6'),
 'ArthurParameters.Split.Arthur': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 75, 5,
                                   '9b6c11d505c8'),
 'ArthurParameters.Split.InSpectrum': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 69, 5,
                                       '5ce4fab0b9a3'),
 'ArthurParameters.Split.place': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 45, 4,
                                  '43aed2bfc326'),
 'ArthurParameters.Split.IsPlaneWave': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 64, 4,
                                        'e7f8ba40009a'),
 'ArthurParameters.Split.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 34, 1,
                                        '7d4b11687deb'),
 'ArthurParameters.Split.hecke': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 61, 2,
                                  '57ee5f1f5f11'),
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
 'ArthurParameters.Chevalley.Arthur': ('GaussianModel/ArthurParameters/Statement.lean', 77, 4, '04074c8b2805'),
 'ArthurParameters.Chevalley.InSpectrum': ('GaussianModel/ArthurParameters/Statement.lean', 59, 5,
                                           '0f20eb842115'),
 'ArthurParameters.Chevalley.place': ('GaussianModel/ArthurParameters/Statement.lean', 37, 3, '8766e9873b7b'),
 'ArthurParameters.matrixAt': ('GaussianModel/ArthurParameters/Statement.lean', 18, 7, '93d3d5a9cb3c'),
 'ArthurParameters.adeleAt': ('GaussianModel/ArthurParameters/Statement.lean', 12, 5, 'de4b5e4c3961'),
 'ArthurParameters.Chevalley.IsPlaneWave': ('GaussianModel/ArthurParameters/Statement.lean', 55, 3,
                                            '79be04ed9e02'),
 'ArthurParameters.Chevalley.IsUnipotent': ('GaussianModel/ArthurParameters/Statement/Group.lean', 39, 2,
                                            '248ae19cb853'),
 'ArthurParameters.Chevalley.cochar': ('GaussianModel/ArthurParameters/Statement/Group.lean', 36, 2,
                                       'fd9d311ececd'),
 'ArthurParameters.Chevalley.hecke': ('GaussianModel/ArthurParameters/Statement.lean', 52, 2, '57ee5f1f5f11'),
 'ArthurParameters.Chevalley.Space': ('GaussianModel/ArthurParameters/Statement.lean', 45, 1, '620711c24cea'),
 'ArthurParameters.Chevalley.integral': ('GaussianModel/ArthurParameters/Statement.lean', 49, 2,
                                         'e6b75bf0b840'),
 'ArthurParameters.Chevalley.rational': ('GaussianModel/ArthurParameters/Statement.lean', 42, 1,
                                         'bdcca9592d1a'),
 'ArthurParameters.Chevalley.points': ('GaussianModel/ArthurParameters/Statement/Group.lean', 34, 1,
                                       '1397f728d389'),
 'ArthurParameters.Chevalley.exp': ('GaussianModel/ArthurParameters/Statement/Group.lean', 28, 2,
                                    '3f3f856c90e5'),
 'ArthurParameters.HasArthurForm': ('GaussianModel/ArthurParameters/Statement.lean', 67, 6, '85d74221c700'),
 'ArthurParameters.Split': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 15, 10, '4e1c787fea54'),
 'ArthurParameters.Chevalley': ('GaussianModel/ArthurParameters/Statement/Group.lean', 15, 10, '6041eb62c139'),
 'ArthurParameters.Datum': ('GaussianModel/ArthurParameters/Statement/Reductive.lean', 11, 3, '380804d5a2dd'),
 'ArthurParameters.Cartan': ('GaussianModel/ArthurParameters/Statement/Group.lean', 9, 3, '82358d66e59f')}
# the library's part by the first part of the name: the largest
TOPS = [('Real', 213), ('NumberField', 211), ('UniformSpace', 162), ('Complex', 142), ('Rat', 135), ('Nat', 132),
 ('WithZero', 130), ('IsDedekindDomain', 118), ('Int', 108), ('Set', 104), ('Pi', 98), ('ENNReal', 94)]
# the library's declarations the project's refer to directly; the three most referred to
CITED = (325, [('Fintype', 57), ('DecidableEq', 56), ('Matrix', 47)])


def build():
    return reading.build(ID, GATE, dict(UNDER=UNDER, PLACED=PLACED, STATEMENTS=STATEMENTS, TOPS=TOPS, CITED=CITED))
