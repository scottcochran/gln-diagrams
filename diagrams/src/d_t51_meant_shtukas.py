"""T51 — A statement interpreted: `AbelianMotives.shtukas`, each declaration beside a reading.

The gate is stated in 143 declarations, which T42 quotes; 11 of them are also needed to state `Points.main` and
are read on T50 (`READ_IN`). Here the other 132 are set beside what they say in ordinary mathematical words. The
setting is one the repository builds for itself, so many readings say the form of a line and name what they
cannot place. The readings (`READING`) and the cards (`SUMMARY`) are this poster's own; the build checks only
that each reading is still tied to the text it reads (`interpreting.py`)."""
import types

import interpreting

ID, SLUG = "T51", "meant-shtukas"
GATE = "AbelianMotives.shtukas"

# What the files say: the declarations quoted, their lines, those read on another poster, the readings; and
# for the gate and each declaration read here its file, line, lines and sha256[:12]. A change means: re-read.
COUNTS = (143, 651, 11, 209)
READ_IN = {'GaussianFoundations.RankLattice.metric': 'T50',
 'GaussianFoundations.exc': 'T50',
 'GaussianFoundations.RankLattice': 'T50',
 'GaussianFoundations.Degrees': 'T50',
 'GaussianFoundations.Places': 'T50',
 'GaussianFoundations.Ranked': 'T50',
 'GaussianFoundations.Sited': 'T50',
 'GaussianFoundations.Tensor': 'T50',
 'GaussianFoundations.Sheaves': 'T50',
 'GaussianFoundations.World': 'T50',
 'GaussianFoundations.Lin': 'T50'}
STATEMENTS = {'AbelianMotives.shtukas': ('Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean',
                            10,
                            1,
                            '72bcb5ef78f6'),
 'AbelianMotives.Shtukas': ('Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean',
                            7,
                            2,
                            'f6d6b3c2ceb4'),
 'ShtukaTheory.LangTheoremOverIntegers': ('Motives/AbelianVarieties/Shtukas/Statement/LangTheorem.lean',
                                          6,
                                          9,
                                          '39cf5888eef3'),
 'ShtukaTheory.Fibre.Closed': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 74, 5, 'f7417faba6ac'),
 'ShtukaTheory.Fibre.Bdd': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 89, 4, '936ae249f42f'),
 'ShtukaTheory.Fibre.Mor': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 69, 2, '8cb0ffbac384'),
 'ShtukaTheory.Fibre.Same': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 63, 2, '8639647fff03'),
 'FiniteCoverTheory.Flags.meanSquare': ('GaussianModel/FiniteCovers/Algebraicity/Flags/Defs.lean',
                                        16,
                                        1,
                                        '7838df3e35e3'),
 'GaussianFoundations.Flag.d2': ('GaussianModel/Foundations/Flag/Defs.lean', 59, 1, '1e74e8720bcb'),
 'GaussianFoundations.Flag.Sq': ('GaussianModel/Foundations/Motives/FlagGeometry/Defs.lean',
                                 29,
                                 2,
                                 '46950ab27da0'),
 'ShtukaTheory.Spaces.oplus': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                               47,
                               1,
                               '0e6a20f3c099'),
 'GaussianFoundations.Flag.instAdd': ('GaussianModel/Foundations/Flag/Sum.lean', 60, 2, '9b41142e67b3'),
 'GaussianFoundations.Flag.joint_real_le_add_eq_rk_glb': ('GaussianModel/Foundations/Flag/Sum.lean',
                                                          51,
                                                          8,
                                                          'be8d898a9f7e'),
 'GaussianFoundations.Flag.glb': ('GaussianModel/Foundations/Flag/CompleteLattice.lean',
                                  24,
                                  1,
                                  '091440526adb'),
 'GaussianFoundations.Flag.exists_tendsto_finset_inf': ('GaussianModel/Foundations/Flag/CompleteLattice.lean',
                                                        20,
                                                        1,
                                                        '0a555549d801'),
 'GaussianFoundations.Flag.memLp_add': ('GaussianModel/Foundations/Flag/JointLaw.lean',
                                        123,
                                        1,
                                        '0e97d2ee49dc'),
 'GaussianFoundations.Flag.joint': ('GaussianModel/Foundations/Flag/Defs.lean', 53, 1, 'dc8af9488231'),
 'GaussianFoundations.Flag.IsJoint': ('GaussianModel/Foundations/Flag/Defs.lean', 49, 3, '47acabeedc92'),
 'ShtukaTheory.shear': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 10, 5, '1d0b61548892'),
 'ShtukaTheory.Index.Modulus': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 34, 1, '71d5c474409d'),
 'ShtukaTheory.Index.SizeLE': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 22, 1, '994e26b1f820'),
 'ShtukaTheory.Fibre.IsLattice': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 97, 6, '81a0bdbfeda8'),
 'ShtukaTheory.Index.Null': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 57, 2, 'e0265c6f3278'),
 'ShtukaTheory.Index.IntSize': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 63, 1, 'b4732087fd38'),
 'ShtukaTheory.Shtuka.Z': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                           114,
                           1,
                           '173341a26bbc'),
 'ShtukaTheory.GalRep.shtuka': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                80,
                                2,
                                'f535c655c159'),
 'ShtukaTheory.GalRep.tensor': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                78,
                                1,
                                'e62fb27ba79c'),
 'ShtukaTheory.GalRep.spread': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                73,
                                2,
                                '2d00e227a5fa'),
 'ShtukaTheory.GalRep.mark': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                              70,
                              2,
                              'fe86599a55a3'),
 'ShtukaTheory.Spaces.along': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 22, 2, '9a1df5f0bf32'),
 'ShtukaTheory.haar': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                       21,
                       1,
                       '97f824ffe640'),
 'ShtukaTheory.countPrimes': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                              23,
                              1,
                              'b740cba9fb01'),
 'ShtukaTheory.GalRep.raw': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                             66,
                             1,
                             '3683d3c37120'),
 'ShtukaTheory.Galois.window': ('Motives/AbelianVarieties/Shtukas/Galois/Defs.lean', 13, 1, 'c678ece4d0b9'),
 'ShtukaTheory.GalRep.frame': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                               63,
                               1,
                               'f08d097b74d5'),
 'ShtukaTheory.GalRep.cls': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                             59,
                             1,
                             'c7ca9519cb0d'),
 'ShtukaTheory.GalRep.expo': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                              61,
                              1,
                              'dc5331ce28f9'),
 'ShtukaTheory.GalRep.IsFrame': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                 55,
                                 3,
                                 'b9dd5eeebb45'),
 'ShtukaTheory.GalRep.win': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                             76,
                             1,
                             '67f0b24560a6'),
 'ShtukaTheory.Spaces.move': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                              45,
                              1,
                              '52eb00dc10a1'),
 'ShtukaTheory.Spaces.β': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 29, 2, 'a65c18c52a09'),
 'ShtukaTheory.Res.val': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 91, 1, 'bf417eddbe53'),
 'ShtukaTheory.Shtuka.resEquiv': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                  29,
                                  5,
                                  '94f1e6d9e31c'),
 'ShtukaTheory.HeightedPlaceSystem.fibre': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean',
                                            113,
                                            10,
                                            'da07984b72c7'),
 'ShtukaTheory.Formula.eval': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                               142,
                               4,
                               '1803c6b03952'),
 'ShtukaTheory.Spaces.Exact': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                               53,
                               2,
                               'ae630c3fa216'),
 'ShtukaTheory.Spaces.inr': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                             42,
                             1,
                             'f26ca598d873'),
 'ShtukaTheory.Formula': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                          137,
                          4,
                          'c7c486cfcf7d'),
 'ShtukaTheory.HeightedPlaceSystem.Fibre': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean',
                                            109,
                                            1,
                                            '868bb40d4aea'),
 'ShtukaTheory.Fibre.partMod': ('Motives/AbelianVarieties/Shtukas/LangTheorem/Defs.lean',
                                20,
                                2,
                                '65c4b52ea406'),
 'ShtukaTheory.Fibre.N': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 98, 1, '9ed2b81ca594'),
 'ShtukaTheory.Fibre.hom': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 96, 1, 'bf2522b9af2e'),
 'ShtukaTheory.Res.map': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 87, 2, '0e5eec94c55a'),
 'ShtukaTheory.Fibre.Spans': ('Motives/AbelianVarieties/Shtukas/LangTheorem/Defs.lean',
                              23,
                              9,
                              '823912c39578'),
 'ShtukaTheory.Fibre.E': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 89, 1, '5a495ea1771d'),
 'ShtukaTheory.Fibre.noises': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 84, 1, 'c1123c344a22'),
 'ShtukaTheory.Noises': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 21, 32, 'ae4045ee4fc1'),
 'ShtukaTheory.Fibre': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 34, 11, 'aa3082e23f5c'),
 'ShtukaTheory.Shtuka.GoodPlace': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                                   123,
                                   2,
                                   '0004804c94cd'),
 'ShtukaTheory.Index.PowSize': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 60, 2, 'a09975a6fa50'),
 'ShtukaTheory.Index.HasSize': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 28, 3, '0e98909e7cc8'),
 'ShtukaTheory.Res': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 79, 1, 'd9f8711dff85'),
 'ShtukaTheory.Shtuka.Small': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                               102,
                               9,
                               'd270b7aad57d'),
 'ShtukaTheory.mults': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 75, 1, 'f373def6c1db'),
 'ShtukaTheory.GalRep': ('Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean',
                         37,
                         10,
                         '8d32d0bcc7b1'),
 'ShtukaTheory.Adic': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 54, 8, '781208664cb8'),
 'ShtukaTheory.Scaling.TheoremC': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean',
                                   61,
                                   4,
                                   '0b05ee1ce93d'),
 'ShtukaTheory.Scaling.horizontal': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean',
                                     35,
                                     2,
                                     'dd1755c802ba'),
 'ShtukaTheory.Scaling.mean': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean', 33, 1, '6cf7571684f3'),
 'GaussianFoundations.Flag.comp': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                   75,
                                   3,
                                   '3e46b49c1f07'),
 'GaussianFoundations.Flag.Score.memLp': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                          55,
                                          3,
                                          '4eca8685cdcc'),
 'GaussianFoundations.Flag.law_univ': ('GaussianModel/Foundations/Flag/Defs.lean', 41, 1, 'e702d700aeb5'),
 'GaussianFoundations.Flag.ofVar': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                    9,
                                    5,
                                    'bafe629c8712'),
 'GaussianFoundations.Flag.law': ('GaussianModel/Foundations/Flag/Defs.lean', 37, 1, '15393b426a65'),
 'GaussianFoundations.Flag.on': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                 62,
                                 1,
                                 'fe05378f7ab2'),
 'GaussianFoundations.Flag.Score': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                    19,
                                    4,
                                    '76d478be13c1'),
 'ShtukaTheory.System.Hom.flag': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                                  95,
                                  1,
                                  'b699337469ef'),
 'FiniteCoverTheory.Flags.flagImage₂': ('GaussianModel/FiniteCovers/Algebraicity/Flags/Defs.lean',
                                        45,
                                        1,
                                        '39c3690b75e9'),
 'GaussianFoundations.Flag.instZero': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                       137,
                                       1,
                                       '20031d89d080'),
 'GaussianFoundations.Flag.const': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                    132,
                                    1,
                                    '8bbbef3c0729'),
 'GaussianFoundations.Flag.ind': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                  121,
                                  8,
                                  'f8af4dc2d33c'),
 'GaussianFoundations.Flag.Score.const': ('GaussianModel/Foundations/Flag/MonotoneFunctions.lean',
                                          33,
                                          1,
                                          '4ac63938431c'),
 'GaussianFoundations.Flag.map': ('GaussianModel/Foundations/Flag/Map.lean', 53, 2, '5a45e0a4771d'),
 'GaussianFoundations.Flag.IsLaw': ('GaussianModel/Foundations/Flag/Defs.lean', 8, 5, 'e99e2c00d30e'),
 'GaussianFoundations.Flag.Map': ('GaussianModel/Foundations/Flag/Defs.lean', 72, 6, 'b4d0bb9c901e'),
 'ShtukaTheory.Preworld.height': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean',
                                  30,
                                  1,
                                  'f10adedb20b3'),
 'ShtukaTheory.Preworld.frob': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean',
                                28,
                                1,
                                '0fe35af609cf'),
 'ShtukaTheory.AlgebraicPrime.frob': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                      52,
                                      1,
                                      'e7af86eed527'),
 'ShtukaTheory.AlgebraicPrime.IsFrob': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                        48,
                                        1,
                                        'bb7869df5d42'),
 'ShtukaTheory.AlgebraicPrime.base': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                      46,
                                      1,
                                      '85723e93fb5e'),
 'ShtukaTheory.AlgebraicPrime.exists_over': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                             38,
                                             7,
                                             'ef204df2508f'),
 'ShtukaTheory.Qbar': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                       7,
                       1,
                       '0c2cbc781059'),
 'ShtukaTheory.System.Hom': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                             85,
                             9,
                             '09b9cb820d0e'),
 'ShtukaTheory.Spaces.Flag': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                              40,
                              1,
                              '00bd99426249'),
 'GaussianFoundations.Flag': ('GaussianModel/Foundations/Flag/Defs.lean', 15, 4, 'e9cb36422544'),
 'ShtukaTheory.Spaces': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                         26,
                         8,
                         '1587a9bfd7e7'),
 'ShtukaTheory.Scaling.Level.Sees': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean',
                                     21,
                                     1,
                                     'bb59dd6146ef'),
 'ShtukaTheory.Preworld': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean',
                           11,
                           9,
                           'a7681c13e5a2'),
 'ShtukaTheory.Scaling.Level.Good': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean',
                                     19,
                                     1,
                                     'bc9b49ded5f0'),
 'ShtukaTheory.System': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean',
                         58,
                         26,
                         '5fbefa1df987'),
 'ShtukaTheory.AlgebraicPrime': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                                 12,
                                 5,
                                 '7fd20a9fa038'),
 'ShtukaTheory.GalQ': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                       8,
                       1,
                       '5ca15c8236e3'),
 'ShtukaTheory.Scaling.Level': ('Motives/AbelianVarieties/Shtukas/Scaling/Defs.lean', 9, 4, '18293bc2fb55'),
 'ShtukaTheory.Weight': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean',
                         66,
                         5,
                         '83ae75c7824d'),
 'ShtukaTheory.HeightedPlaceSystem.In': ('Motives/AbelianVarieties/Shtukas/Model/Defs.lean',
                                         18,
                                         12,
                                         '44a596c2f18e'),
 'ShtukaTheory.Statement.RepresentationHasShtuka': ('Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean',
                                                    49,
                                                    6,
                                                    'f99bdcdfb488'),
 'ShtukaTheory.Statement.ShtukaOf': ('Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean',
                                     30,
                                     18,
                                     '36f6a777c184'),
 'ShtukaTheory.Spaces.Boxes': ('Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean', 27, 1, '1b3ec29ba184'),
 'Weights.Statement.IsFrobeniusAt': ('GaussianModel/SteinbergRankThree/Automorphic/GL3/ConverseTheorem/Weights/Statement.lean',
                                     31,
                                     2,
                                     '69732e1cf14c'),
 'ShtukaTheory.Statement.Spanned': ('Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean',
                                    11,
                                    1,
                                    'aca0ba299998'),
 'Weights.Statement.ResidueFieldSize': ('GaussianModel/SteinbergRankThree/Automorphic/GL3/ConverseTheorem/Weights/Statement.lean',
                                        29,
                                        1,
                                        'cccfceb8e102'),
 'Weights.Statement.IsNumberFieldGaloisRepresentation': ('GaussianModel/SteinbergRankThree/Automorphic/GL3/ConverseTheorem/Weights/Statement.lean',
                                                         37,
                                                         3,
                                                         '1b7b5feaad52'),
 'Weights.Statement.SmallTrace': ('Motives/Weights/Statement.lean', 23, 1, 'f1c5c80c678d'),
 'Weights.Statement.NumberFieldGaloisGroup': ('GaussianModel/SteinbergRankThree/Automorphic/GL3/ConverseTheorem/Weights/Statement.lean',
                                              23,
                                              1,
                                              '4a839d283393'),
 'Weights.Statement.Place': ('GaussianModel/SteinbergRankThree/Automorphic/GL3/ConverseTheorem/Weights/Statement.lean',
                             25,
                             1,
                             '0e0f5992e2be'),
 'ShtukaTheory.ModelOverPrimes.Zones.D': ('Motives/AbelianVarieties/Model/PrimeDivisors.lean',
                                          90,
                                          2,
                                          '06d573262dd9'),
 'GaussianFoundations.ddeg': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                              73,
                              1,
                              'ec0cc290a141'),
 'GaussianFoundations.Lin.Div': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                                 71,
                                 1,
                                 '659e0afbc970'),
 'GaussianFoundations.Divisors': ('GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean',
                                  33,
                                  6,
                                  'c734f607afde'),
 'ShtukaTheory.ModelOverPrimes.Zones': ('Motives/AbelianVarieties/Model/PrimeDivisors.lean',
                                        61,
                                        6,
                                        'ac82c675785d'),
 'ShtukaTheory.ModelOverPrimes.oneOver': ('Motives/AbelianVarieties/Model/PrimeDivisors.lean',
                                          27,
                                          1,
                                          'fe3ab704ef92'),
 'ShtukaTheory.ModelOverPrimes.natOf': ('Motives/AbelianVarieties/Model/PrimeDivisors.lean',
                                        18,
                                        1,
                                        '8290a7c241d6'),
 'ShtukaTheory.ModelOverPrimes.exists_label': ('Motives/AbelianVarieties/Model/PrimeDivisors.lean',
                                               12,
                                               5,
                                               '8f3934dae83a'),
 'ShtukaTheory.ModelOverPrimes.Sites': ('Motives/AbelianVarieties/Model/Places.lean', 92, 5, '982388fb061b'),
 'GaussianFoundations.PrimeDivisors': ('GaussianModel/Foundations/Defs/Code.lean', 19, 5, '2aac87921a58'),
 'ShtukaTheory.Positive.Motive.IsPositive': ('Motives/AbelianVarieties/Shtukas/Positivity/Statement.lean',
                                             36,
                                             2,
                                             'a85bd76866f6'),
 'ShtukaTheory.Positive.Motive.Fixed': ('Motives/AbelianVarieties/Shtukas/Positivity/Statement.lean',
                                        26,
                                        9,
                                        '02bab5f71525'),
 'ShtukaTheory.Index': ('Motives/AbelianVarieties/Shtukas/Fibre/Index.lean', 7, 6, '268d84b66a6e'),
 'ShtukaTheory.Spot': ('Motives/AbelianVarieties/Shtukas/Basic/AnchoredPlaces.lean', 7, 3, 'e26b63626c5f'),
 'AbelianMotives.Base': ('Motives/AbelianVarieties/Model/BaseHypothesis.lean', 24, 20, 'b4bf31c5fdb2'),
 'ShtukaTheory.HeightedPlaceSystem': ('Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean',
                                      42,
                                      57,
                                      '619f0091a404'),
 'ShtukaTheory.NoisesExist': ('Motives/AbelianVarieties/Shtukas/Noise/Defs.lean', 54, 2, '75128e80581a'),
 'ShtukaTheory.Positive.Motive': ('Motives/AbelianVarieties/Shtukas/Positivity/Statement.lean',
                                  7,
                                  16,
                                  'd37a76d1cd14')}

SUMMARY = [
    ("In a paragraph: the poster's reading", "amber", [
        "The statement is an existence statement in a setting the repository defines itself. Its objects: a "
        "**flag**, a decreasing family of elements of a lattice with a rank, indexed by the real numbers, "
        "whose ranks are the tail of a measure of finite second moment (the law of its slopes); a "
        "**system**, a family of such lattices `L Ω` indexed by finite sets, with maps, sums and Gaussian "
        "charts; a **heighted place system**, a system with a height, a measure space of places each "
        "carrying a prime and an element of the absolute Galois group of ℚ, reductions at the places, and an "
        "operation `hn` that averages flags over the primes.",
        "Families are taken along an **index**: a set with an ultrafilter and a scale tending to infinity. A "
        "Galois representation with values in a ring gives **boxes** of flags, its shtuka.",
        "**The statement:** noises exist, and there are a base, sites over it and a heighted place system "
        "realised in those sites for which four things hold: a scaling identity (`TheoremC`); every "
        "semisimple ℓ-adic Galois representation of a number field with small integral Frobenius traces has a"
        " shtuka (`RepresentationHasShtuka`); a finiteness statement the text calls Lang's theorem over the "
        "integers; and every positive motive is positive.",
    ]),
    ("What the poster can and cannot say", "blue", [
        "**What it can say.** What each line asks, in the words of the line; which lines are data, which are "
        "axioms a structure carries, and which are conclusions. The parts of the text about Galois groups, "
        "Frobenius elements, absolute values and ℓ-adic representations are ordinary and are read as such.",
        "**What it cannot say.** What a shtuka in this sense is for, or how it relates to the shtukas of the "
        "literature. The words flag, height, Harder–Narasimhan, lattice and noise are used in the text for "
        "objects of its own; the poster reads the definitions and does not vouch for the words.",
        "**Where the statement is strong.** It begins with `∃`: the base, the sites and the place system are "
        "asserted to exist. `AbelianMotives.Base` alone has 19 fields, among them worlds with sheaves and "
        "places as on `T50`, and structures the text names `Frobenii`, `Spread`, `Extension`, `Realisation`.",
        "**What is not said here.** That the four conclusions mean what their names suggest. That needs the "
        "setting to be understood, and this poster reads only its text.",
    ]),
    ("What the poster did not read", "grey", [
        "Fields and bodies use many names that are not needed to state the gate and are not among the 143. "
        "Among them: `Vec`, `ball`, `Hat`, `act`, `proj`, `Independent`, `LowLattice`, `AtPrimes`, `FrobAt`, "
        "`matrixOf`, `generic`, `DegOne`, `Good`, `IsTrace`, `Poly`, `IsInertia`, `Simple`, `pri`, `meet`, "
        "`IsChart`, `gauss`, `IsSpec`, `IsEmb`, `State`, `Def`, `dim`, `shift`, `pair`, `dist₁`, "
        "`gradedFlagDist`, `extendedHeight`, `Site`, `PrimePlace`, `LiesOver`, `anchored`, `mover`, `nearly`, "
        "`Negligible`, and the structures named in `Base`. Each is read as a name.",
        "11 declarations shared with `Points.main` (`Lin`, `World`, `Degrees`, `Sheaves`, `Places` and "
        "others) are read on `T50` and only named here.",
        "Some of the declarations are theorems or carry proofs; each proof is named as a proof and not "
        "followed.",
    ]),
]

ST = "ShtukaTheory."
GF = "GaussianFoundations."
FC = "FiniteCoverTheory."
WS = "Weights.Statement."

READING = {
    "AbelianMotives.shtukas": [
        (1, 1, ["theorem shtukas : Shtukas"],
         "The gate asserts one proposition, `Shtukas`, with no hypotheses."),
    ],
    "AbelianMotives.Shtukas": [
        (1, 1, ["∃ (_ : NoisesExist) (B : Base) (S : ModelOverPrimes.Sites B.zones.D) (W : HeightedPlaceSystem)",
                "Nonempty (W.In S)"],
         "Noises exist, and there are a base `B`, sites `S` over the prime divisors of its zones, and a "
         "heighted place system `W` that can be realised in `S`, such that"),
        (2, 2, ["Scaling.TheoremC W ∧ Statement.RepresentationHasShtuka W ∧ LangTheoremOverIntegers W",
                "∀ m : Positive.Motive, m.IsPositive W"],
         "`W` satisfies the scaling theorem, every suitable Galois representation has a shtuka in `W`, Lang's "
         "theorem over the integers holds for `W`, and every positive motive is positive for `W`."),
    ],
    ST + "LangTheoremOverIntegers": [
        (1, 3, ["(I : Index)", "[CommRing R] [Adic R] [Ring O] [Algebra R O]", "[Module.Free R Q] [Module.Finite R Q]",
                "(V : I → GalRep R O)", "(g : I → O →ₗ[R] Q) (ω : I → W.Place)"],
         "For every index `I`, every adic ring `R`, every `R`-algebra `O` and finite free `R`-module `Q`, and "
         "along `I`: Galois representations V_i with values in `O`, a trace `tr`, linear maps g_i from `O` to "
         "`Q`, and places ω_i:"),
        (4, 5, ["Shtuka.Small V tr → GoodPlace W V ω", "Function.Surjective (g i)",
                "Commute ((V i).ρ (W.frob (ω i))) z", "(W.fibre I ω 0).Closed (Z W V 1) g"],
         "if the family is small and the places good; the g_i are eventually onto; the elements they kill "
         "commute with the Frobenius at ω_i; the shtuka of the family at scale 1 is closed for `g` in the "
         "fibre at the places;"),
        (6, 8, ["∀ T > 0, ∃ ν₀", "I.PowSize R n ν", "(∀ᶠ i in I.𝒰, s i ≤ W.char (ω i))",
                "(W.fibre I ω 0).partMod (Z W V s) g n t = (W.fibre I ω 0).partMod (Z W V 1) g n t"],
         "and, for every size T > 0, from some size of modulus on (depending on T): for a modulus `n` of that "
         "size and a level `t` ≤ `n` of size T, the part of the shtuka killed by `g` at (n, t) is the same at "
         "every scale `s` between 1 and the prime of the place as at scale 1;"),
        (9, 9, ["∃ (k : ℕ) (x : Fin k → I → O) (τ : Fin k → ℝ)", "(W.fibre I ω 0).Spans (Z W V 1) g x τ T"],
         "then finitely many families of elements x_j of `O`, with exponents τ_j, span that part, for every "
         "bound `T`. The poster reads: a finite generation statement."),
    ],
    ST + "Fibre.Closed": [
        (1, 3, ["(Y : ∀ i, (S i).Boxes R M) (g : I → M →ₗ[R] M')", "(_ : Module.Free R P) (_ : Module.Finite R P)",
                "φ.IsLattice Y' ∧ φ.Bdd Y Y' f a"],
         "The boxes `Y` on `M` are closed for the maps g_i: there are a finite free module `P` with boxes `Y'` "
         "that are a lattice, and maps f_i from `M` to `P` bounded from `Y` to `Y'`,"),
        (4, 5, ["I.Null R fun i => f i - h i ∘ₗ g i", "I.IntSize m b", "I.Null R fun i => m i • g i - h i ∘ₗ f i"],
         "such that `f` factors through `g` up to a null family, and an integer multiple of `g`, of "
         "controlled size, factors through `f` up to a null family. The poster reads: the image of `g` is "
         "commensurable with a lattice."),
    ],
    ST + "Fibre.Bdd": [
        (1, 4, ["(f : I → M →ₗ[R] M') (a : ℝ)", "I.Modulus n → t ≤ n → t' ≤ n",
                "I.SizeLE (fun i => (Adic.L R : ℝ) ^ t i / (Adic.L R : ℝ) ^ t' i) (-a)",
                "φ.Mor (fun i => Y i (n i) (t i)) (fun i => Y' i (n i) (t' i)) fun i => Res.map (n i) (f i)"],
         "The maps f_i are bounded with exponent `a` from the boxes `Y` to the boxes `Y'`: for every modulus "
         "`n` and levels `t`, `t'` below it whose difference has size at most −a, the reduction of `f` modulo "
         "L^n is a morphism from the box of `Y` at (n, t) to the box of `Y'` at (n, t')."),
    ],
    ST + "Fibre.Mor": [
        (1, 2, ["(f : ∀ i, X i →+ X' i)", "(S i).move (shear (f i)) ((S i).oplus (Y i) (Y' i))"],
         "The maps f_i are a morphism from the flags `Y` to the flags `Y'`: shearing the sum of the two flags "
         "by `f` gives the same flags, in the sense of `Same`."),
    ],
    ST + "Fibre.Same": [
        (1, 2, ["∀ ε > 0, ∀ᶠ c in 𝓝[>] 0, ∀ᶠ i in I.𝒰", "≤ ε * √(I.U i)"],
         "Two families of flags are the same in the fibre: for every ε, for all small enough positive `c`, "
         "along the ultrafilter the reductions at level `c` of the two flags are within ε times the square "
         "root of the scale."),
    ],
    FC + "Flags.meanSquare": [
        (1, 1, ["MetricSpace (GaussianFoundations.Flag α)", "Flag.Sq.mk"],
         "The flags of a rank lattice are a metric space, with the distance of `Flag.Sq`: the mean square "
         "distance."),
    ],
    GF + "Flag.d2": [
        (1, 1, ["√(∫ p, (p.1 - p.2) ^ 2 ∂joint y z)"],
         "The mean square distance of two flags: the L² norm of the difference of the two slopes under "
         "their joint law."),
    ],
    GF + "Flag.Sq": [
        (1, 2, ["structure Sq", "val : Flag α"],
         "A flag under another name, so that it can carry the mean square metric."),
    ],
    ST + "Spaces.oplus": [
        (1, 1, ["S.Flag (Ω × Ω')", "flagImage₂ (S.inl Ω') y + flagImage₂ (S.inr Ω) y'"],
         "The sum of a flag on Ω and a flag on Ω', a flag on the product: each is carried to the product and "
         "the two are added."),
    ],
    GF + "Flag.instAdd": [
        (1, 2, ["Add (Flag α)", "glb fun a : ℚ => y a ⊔ z (c - a)"],
         "The sum of two flags: at level `c` it is the meet over rational `a` of the join of `y` at `a` and `z` "
         "at c − a. The slopes add under the joint law; the second line is the proofs that this is a flag."),
    ],
    GF + "Flag.joint_real_le_add_eq_rk_glb": [
        (1, 1, ["(joint y z).real {p | c ≤ p.1 + p.2} = rk (glb fun a : ℚ => y a ⊔ z (c - a))"],
         "A theorem: the joint law gives the set where the two slopes add to at least `c` the rank of the "
         "sum flag at `c`."),
        (2, 8, ["tendsto_nhds_unique", "exists_rat_btwn"],
         "Its proof. Not read."),
    ],
    GF + "Flag.glb": [
        (1, 1, ["(exists_tendsto_finset_inf Y).choose"],
         "The meet of a family in a rank lattice: the limit of the meets of its finite subfamilies, chosen "
         "by the theorem that the limit exists."),
    ],
    GF + "Flag.exists_tendsto_finset_inf": [
        (1, 1, ["∃ a, Tendsto (fun s : Finset ι => s.inf Y) atTop (𝓝 a)"],
         "A theorem: the meets of the finite subfamilies converge. The rest of the line is its proof."),
    ],
    GF + "Flag.memLp_add": [
        (1, 1, ["MemLp (fun p => p.1 + p.2) 2 (joint y z)"],
         "A theorem: the sum of the two slopes is square-integrable under the joint law. The rest of the "
         "line is its proof."),
    ],
    GF + "Flag.joint": [
        (1, 1, ["Measure (ℝ × ℝ)", "Classical.epsilon (IsJoint y z)"],
         "The joint law of two flags: a measure on the plane that `IsJoint` holds of, chosen by the axiom of "
         "choice."),
    ],
    GF + "Flag.IsJoint": [
        (1, 3, ["μ.map Prod.fst = y.law", "μ.real (Ici s ×ˢ Ici t) = rk (y s ⊓ z t)"],
         "A measure on the plane is a joint law of `y` and `z`: its first marginal is the law of `y`, and it "
         "gives the quadrant above (s, t) the rank of the meet of `y` at `s` and `z` at `t`."),
    ],
    ST + "shear": [
        (1, 2, ["(f : X →+ X') : X × X' ≃ X × X'", "toFun x := (x.1, x.2 + f x.1)"],
         "The shear by an additive map `f`: (x, x') goes to (x, x' + f(x)), a bijection of the product."),
        (3, 5, ["invFun x := (x.1, x.2 - f x.1)", "left_inv"],
         "Its inverse and the proofs. Not read."),
    ],
    ST + "Index.Modulus": [
        (1, 1, ["∃ C : ℝ, ∀ᶠ i in I.𝒰, (n i : ℝ) ≤ C * I.U i"],
         "A family of natural numbers is a modulus: along the ultrafilter it is at most a constant times the "
         "scale."),
    ],
    ST + "Index.SizeLE": [
        (1, 1, ["∀ b > a, ∀ᶠ i in I.𝒰, |m i| ≤ Real.exp (b * I.U i)"],
         "A family of real numbers has size at most `a`: for every `b` above `a` it is eventually at most "
         "e^(b·scale) in absolute value."),
    ],
    ST + "Fibre.IsLattice": [
        (1, 3, ["I.Modulus n → t ≤ n", "φ.Box (fun i => Y i (n i) (t i)) fun i => (Res.down R M (n i) (t i)).ker"],
         "The boxes `Y` are a lattice: for every modulus `n` and level `t` below it, the box at (n, t) is a "
         "box for the kernel of the reduction from level `n` to level `t`;"),
        (4, 4, ["I.SizeLE (fun i => m i) a → φ.Bdd Y Y (fun i => m i • .id) a"],
         "multiplication by integers of size at most `a` is bounded with exponent `a`;"),
        (5, 6, ["n' ≤ n → t ≤ n'", "Res.down R M (n i) (n' i)"],
         "and reduction from a modulus to a smaller one is a morphism of the boxes."),
    ],
    ST + "Index.Null": [
        (1, 2, ["(x : I → M)", "∀ n, I.Modulus n → ∀ᶠ i in I.𝒰, x i ∈ mults R M (n i)"],
         "A family of elements of a module is null: for every modulus `n` it is eventually divisible by "
         "L^n."),
    ],
    ST + "Index.IntSize": [
        (1, 1, ["I.HasSize (fun i => |(m i : ℝ)|) a"],
         "A family of integers has size `a`: its absolute values do."),
    ],
    ST + "Shtuka.Z": [
        (1, 1, ["(s : I → ℝ) : I → W.Boxes R O", "(V i).shtuka W (s i)"],
         "The shtukas of a family of Galois representations at the scales s_i."),
    ],
    ST + "GalRep.shtuka": [
        (1, 2, ["(s : ℝ) : W.Boxes R O", "V.tensor W s (W.β R) n t", "TensorProduct.rid R O"],
         "The shtuka of a Galois representation `V` at scale `s`: boxes on `O`, got by tensoring `V` with the "
         "standard boxes β on `R` and identifying `O` tensor `R` with `O`."),
    ],
    ST + "GalRep.tensor": [
        (1, 1, ["W.Boxes R (O ⊗[R] M)", "V.spread W V.frame (win n) s (Y n t)"],
         "The tensor of `V` with boxes `Y` on a module `M`, at scale `s`: at (n, t), the spread of the box of "
         "`Y` over the frame of `V`, with the window `win n`."),
    ],
    ST + "GalRep.spread": [
        (1, 2, ["(A : Set GalQ) (x s : ℝ)", "W.hn fun v", "V.raw A x v / ∫ u, V.raw A x u",
                "mark W (V.ρ v.frob) y"],
         "The spread of a flag `y` over a set `A` of Galois elements: the operation `hn` of `W` applied to "
         "the family, over the algebraic primes `v`, of `y` marked by ρ of the Frobenius at `v`, weighted by "
         "the normalised weight `raw` and scaled by `s` and by the rank of `O`; the result scaled back by "
         "1/s. An average over Frobenius elements of primes in a window."),
    ],
    ST + "GalRep.mark": [
        (1, 2, ["(z : O)", "W.along (Res.map n (TensorProduct.mk R O M z)) y"],
         "A flag `y` on `M` modulo L^n marked by an element `z` of `O`: carried along the map m ↦ z ⊗ m."),
    ],
    ST + "Spaces.along": [
        (1, 2, ["(j : X →+ X') (y : S.Flag X) : S.Flag X'", "∃ e : X × (X' ⧸ j.range) ≃+ X', ∀ x, e (x, 0) = j x",
                "else 0"],
         "A flag carried along an additive map `j`: if the target splits as the source times the cokernel "
         "with `j` the first inclusion, the flag is included and moved by the splitting; if not, the zero "
         "flag."),
    ],
    ST + "haar": [
        (1, 1, ["Measure GalQ := Measure.haarMeasure ⊤"],
         "The Haar measure of the absolute Galois group of ℚ, of total mass 1."),
    ],
    ST + "countPrimes": [
        (1, 1, ["Measure.count.restrict {p | p = 0 ∨ p.Prime}"],
         "The counting measure on the natural numbers that are 0 or prime: 0 stands for the infinite "
         "place."),
    ],
    ST + "GalRep.raw": [
        (1, 1, ["v.p ∈ Galois.window V.S x ∧ v.frob ∈ A", "Real.log v.p / v.p"],
         "The weight of an algebraic prime `v`: log p / p if its prime `p` is in the window at `x` and its "
         "Frobenius is in `A`, and 0 otherwise."),
    ],
    ST + "Galois.window": [
        (1, 1, ["Finset.Icc ⌈x⌉₊ ⌊exp (1 / 2) * x⌋₊", "p.Prime ∧ p ∉ S"],
         "The window at `x`: the primes between `x` and √e·x that are not in `S`."),
    ],
    ST + "GalRep.frame": [
        (1, 1, ["⋃ j, V.cls V.expo (Classical.epsilon (V.IsFrame V.expo) j)"],
         "The frame of `V`: the union of the classes, at the exponent of `V`, of the members of a chosen "
         "frame."),
    ],
    ST + "GalRep.cls": [
        (1, 1, ["σ ∈ V.G ∧ V.ρ σ - V.ρ g ∈ mults R O (e + 1)"],
         "The class of `g` at exponent `e`: the elements σ of the group of `V` with ρ(σ) congruent to ρ(g) "
         "modulo L^(e+1)."),
    ],
    ST + "GalRep.expo": [
        (1, 1, ["sInf {e | ∃ g, V.IsFrame e g}"],
         "The exponent of `V`: the least `e` for which a frame exists."),
    ],
    ST + "GalRep.IsFrame": [
        (1, 3, ["(g : Fin (Module.finrank R O) → GalQ)", "g j ∈ V.G",
                "mults R O e ≤ .span R (.range fun j => V.ρ (g j))"],
         "A frame of `V` at exponent `e`: as many elements of the group of `V` as the rank of `O`, whose "
         "images under ρ span at least L^e·O."),
    ],
    ST + "GalRep.win": [
        (1, 1, ["Real.exp (Real.log n ^ 2)"],
         "The window for the modulus `n`: e to the power (log n)²."),
    ],
    ST + "Spaces.move": [
        (1, 1, ["(e : Ω ≃ Ω') (y : S.Flag Ω) : S.Flag Ω'", "flagImage₂ (S.map e) y"],
         "A flag moved by a bijection of the index sets."),
    ],
    ST + "Spaces.β": [
        (1, 2, ["S.Boxes R R", "Res.val x % Adic.L R ^ t", "Res.val x / Adic.L R ^ t", "![-1, 0]"],
         "The standard boxes on `R`: at level `t`, the chart of two partitions of `R` modulo L^n, by the "
         "remainder and by the quotient on division by L^t, with weights −1 and 0."),
    ],
    ST + "Res.val": [
        (1, 1, ["(Adic.toZMod n (Quotient.out x : R)).val"],
         "The natural number below L^n that a residue of `R` modulo L^n stands for."),
    ],
    ST + "Shtuka.resEquiv": [
        (1, 3, ["(e : M ≃ₗ[R] M') : Res R M n ≃ Res R M' n", "Res.map n e.toLinearMap"],
         "An isomorphism of modules gives a bijection of their residues modulo L^n."),
        (4, 5, ["left_inv", "right_inv"],
         "The proofs that the two maps are inverse. Not read."),
    ],
    ST + "HeightedPlaceSystem.fibre": [
        (1, 4, ["(ω : I → W.Place) (Δ : I → ℝ) : W.Fibre I", "R c i := W.R (ω i) (c * Δ i)",
                "red c i := W.red (ω i) (c * Δ i)"],
         "The fibre of `W` along places ω_i with depths Δ_i: at level `c` and index `i`, the reduction of `W` "
         "at the place ω_i to depth c·Δ_i."),
        (5, 10, ["W.antitone_meet", "W.exact_limit I.𝒰 ω Δ p q"],
         "The proofs of the two axioms of a fibre, from the axioms of `W`. Not read."),
    ],
    ST + "Formula.eval": [
        (1, 4, ["(f : α → L) : Formula α → L", "p.eval f ⊓ q.eval f", "p.eval f ⊔ q.eval f"],
         "The value of a formula in a lattice, given values for its variables."),
    ],
    ST + "Spaces.Exact": [
        (1, 2, ["GaussianFoundations.rk (S.inl Ω' X ⊓ S.inr Ω Y) = GaussianFoundations.rk X * GaussianFoundations.rk Y"],
         "The spaces are exact: an element from the first factor and one from the second meet in the product "
         "with rank the product of their ranks. They are independent."),
    ],
    ST + "Spaces.inr": [
        (1, 1, ["S.map (.prodComm _ _) (S.inl Ω X)"],
         "The inclusion of the second factor in a product: the first inclusion, then the swap."),
    ],
    ST + "Formula": [
        (1, 4, ["inductive Formula", "| var (a : α)", "| inf (p q : Formula α)", "| sup (p q : Formula α)"],
         "A lattice formula in variables from α: a variable, a meet of two formulas or a join of two."),
    ],
    ST + "HeightedPlaceSystem.Fibre": [
        (1, 1, ["ShtukaTheory.Fibre I fun _ => W.toSystem"],
         "A fibre over the constant family of systems `W`."),
    ],
    ST + "Fibre.partMod": [
        (1, 2, ["(φ.N fun i => Z i (n i) (t i)) ⊓ (φ.hom fun i => Res.map (n i) (g i)).ker"],
         "The part at (n, t): the noise subgroup of the boxes `Z` at (n, t), meeting the kernel of the "
         "reduction of `g`."),
    ],
    ST + "Fibre.N": [
        (1, 1, ["AddSubgroup (φ.E X) := φ.noises.N Y"],
         "The noise subgroup of a family of flags, from the chosen noises of the fibre."),
    ],
    ST + "Fibre.hom": [
        (1, 1, ["φ.E X →+ φ.E X' := φ.noises.hom f"],
         "The map of noise groups induced by a family of additive maps."),
    ],
    ST + "Res.map": [
        (1, 2, ["(f : M →ₗ[R] M') : Res R M n →+ Res R M' n", "Submodule.mapQ"],
         "A linear map modulo L^n."),
    ],
    ST + "Fibre.Spans": [
        (1, 4, ["structure Spans (T : ℝ) : Prop", "g i (x j i) = 0", "φ.Vec Z (x j) (τ j)", "I.Independent R x"],
         "The families x_j with exponents τ_j span up to `T`: each x_j is eventually killed by `g`, is a "
         "vector of the boxes `Z` with exponent τ_j, and the x_j are independent;"),
        (5, 8, ["y ∈ φ.ball Z T' → φ.act g y = 0", "c j ∈ φ.ball (fun i => (S i).β R) (T' - τ j)",
                "∑ j, φ.act (fun i => .toSpanSingleton R M (x j i)) (c j) = y", "c = 0"],
         "every element of the ball of radius at most `T` that `g` kills is a combination of the x_j with "
         "coefficients in the balls of radius T' − τ_j, and such a combination vanishes only for zero "
         "coefficients;"),
        (9, 9, ["∃ n, I.Modulus n", "φ.proj n (φ.act g y) = 0 → φ.act g y = 0"],
         "and whether `g` kills an element of the ball is decided modulo some modulus."),
    ],
    ST + "Fibre.E": [
        (1, 1, ["Type 1 := φ.noises.E X"],
         "The noise group of a family of abelian groups, from the chosen noises of the fibre."),
    ],
    ST + "Fibre.noises": [
        (1, 1, ["Noises φ := (NoisesExist.nonempty φ).some"],
         "The noises of a fibre: some structure of noises, which `NoisesExist` says there is. The definition "
         "is marked not to be unfolded."),
    ],
    ST + "Noises": [
        (1, 6, ["structure Noises (φ : Fibre I S)", "E (X : I → Type) [∀ i, AddCommGroup (X i)] : Type 1",
                "(∀ i, X i →+ X' i) → E X →+ E X'", "(∀ i, (S i).Flag (X i)) → AddSubgroup (E X)"],
         "Noises for a fibre. The data: for each family X_i of abelian groups an abelian group `E X` with a "
         "dimension; for a family of additive maps a map `hom`; and for a family of flags a subgroup `N`."),
        (7, 13, ["hom (fun _ => .id _) x = x", "hom g (hom f x) = hom (fun i => (g i).comp (f i)) x",
                 "hom (fun i => f i + g i) x = hom f x + hom g x", "(∀ᶠ i in I.𝒰, f i = g i) → hom f = hom g"],
         "`hom` respects identities, composites and sums, and depends on the maps only along the "
         "ultrafilter: `E` is an additive functor on families up to the ultrafilter."),
        (14, 16, ["∀ y, g i y = 0 → ∃ x, f i x = y", "∀ y, hom g y = 0 → ∃ x, hom f x = y"],
         "It is exact: if the maps are eventually exact in the middle, so are the induced ones."),
        (17, 22, ["Def A → Def (A.map (hom f))", "Def (A ⊓ B.comap (hom f))",
                  "dim (A.map (hom f)) + dim (A ⊓ (hom f).ker) = dim A"],
         "The definable subgroups are kept by images and by meets with preimages, and the dimension of a "
         "definable subgroup is that of its image plus that of its kernel."),
        (23, 25, ["φ.State Y → Def (N Y)", "dim ((N Y).map (hom f)) = φ.rk Y f"],
         "The subgroup of a state `Y` is definable, and the dimension of its image under `f` is the rank the "
         "fibre gives to `Y` and `f`."),
        (26, 32, ["φ.Mor Y Y' f ↔ ∀ x ∈ N Y, hom f x ∈ N Y'", "(S i).oplus (Y i) (Y' i)"],
         "For states: `f` is a morphism of flags exactly when it carries the one subgroup into the other; "
         "and an element is in the subgroup of a sum exactly when its two projections are in the two "
         "subgroups. The noises turn flags into subgroups."),
    ],
    ST + "Fibre": [
        (1, 4, ["structure Fibre (I : Index) (S : I → System)", "(S i).Exact", "R : ℝ → I → System",
                "(S i).Hom (R c i)"],
         "A fibre over a family of systems S_i along an index: each S_i is exact, and for each real `c` there "
         "are systems `R c i` with reductions from S_i to them,"),
        (5, 6, ["AntitoneOn", "(.Ioi 0)"],
         "the rank of a meet after reduction decreasing in `c` for positive `c`,"),
        (7, 11, ["(p : Formula (∀ i, (S i).L (Ω i)))", "∀ ε > 0, ∀ᶠ c in 𝓝[>] 0, ∀ᶠ i in I.𝒰", "≤ ε"],
         "and asymptotically exact: for any two lattice formulas in separate factors, for small `c` and "
         "along the ultrafilter, the rank of the meet of their reduced values is within ε of the product of "
         "the ranks."),
    ],
    ST + "Shtuka.GoodPlace": [
        (1, 2, ["extends Good V fun i => W.char (ω i)", "DegOne W V ω"],
         "The places ω_i are good for the family `V`: `Good` for their primes, and `DegOne`. Both are "
         "declared outside what is quoted."),
    ],
    ST + "Index.PowSize": [
        (1, 2, ["I.HasSize (fun i => (Adic.L R : ℝ) ^ n i) ν"],
         "The powers L^(n_i) have size ν."),
    ],
    ST + "Index.HasSize": [
        (1, 3, ["∀ᶠ i in I.𝒰, 0 < m i", "Tendsto (fun i => Real.log (m i) / I.U i) I.𝒰 (𝓝 a)"],
         "A family of real numbers has size `a`: it is eventually positive and its logarithm divided by the "
         "scale tends to `a` along the ultrafilter."),
    ],
    ST + "Res": [
        (1, 1, ["M ⧸ mults R M n"],
         "A module modulo L^n."),
    ],
    ST + "Shtuka.Small": [
        (1, 4, ["structure Small (tr : O →ₗ[R] R) : Prop extends IsTrace tr", "Module.Free R O", "Nontrivial O"],
         "The family `V` with the trace `tr` is small: `tr` is a trace in the sense of `IsTrace`, and `O` is a "
         "finite free module over `R`, not zero;"),
        (5, 6, ["(V i).G.index ≤ C", "∃ e, ∀ᶠ i in I.𝒰, ∃ g, (V i).IsFrame e g"],
         "the groups of the V_i have bounded index, and frames exist at one common exponent;"),
        (7, 7, ["I.Poly fun i => Galois.logSum (V i).S"],
         "the sum of the logarithms of the ramified primes grows polynomially in the scale;"),
        (8, 9, ["v.p.Prime → C ≤ v.p → v.p ∉ (V i).S → v.frob ∈ (V i).G",
                "m ≠ 0 ∧ |m| ≤ v.p ^ C ∧ |u| ≤ v.p ^ C ∧ m * tr ((V i).ρ v.frob) = u"],
         "and at unramified primes `p` from the bound `C` on whose Frobenius lies in the group of V_i, the "
         "trace of Frobenius is a rational number with numerator and denominator at most p^C."),
    ],
    ST + "mults": [
        (1, 1, ["LinearMap.range ((Adic.L R : R) ^ n • LinearMap.id : M →ₗ[R] M)"],
         "The multiples of L^n in a module."),
    ],
    ST + "GalRep": [
        (1, 5, ["structure GalRep (R O : Type)", "G : Subgroup GalQ", "ρ : GalQ → O",
                "∀ g ∈ G, ∀ h ∈ G, ρ (g * h) = ρ g * ρ h"],
         "A Galois representation with values in an `R`-algebra `O`: a subgroup `G` of the absolute Galois "
         "group of ℚ and a map ρ from the whole group to `O`, sending 1 to 1 and multiplicative on `G`;"),
        (6, 6, ["∀ᶠ g in 𝓝 1, g ∈ G ∧ ρ g - 1 ∈ mults R O n"],
         "`G` is open and ρ is continuous at 1 for the L-adic topology;"),
        (7, 10, ["S : Finset ℕ", "v.p ∉ S → v.IsInertia σ → σ ∈ G ∧ ρ σ = 1", "2 ∈ S", "3 ∈ S"],
         "and a finite set `S` of primes, containing 2 and 3, outside which inertia lies in `G` and acts "
         "trivially: ρ is unramified outside `S`."),
    ],
    ST + "Adic": [
        (1, 4, ["class Adic (R : Type) [CommRing R]", "L : ℕ", "1 < L", "Squarefree L"],
         "An adic ring: a commutative ring with a squarefree integer `L` above 1,"),
        (5, 6, ["toZMod (n : ℕ) : R →+* ZMod (L ^ n)", "toZMod n x = 0 ↔ (L : R) ^ n ∣ x"],
         "homomorphisms to the integers modulo L^n whose kernels are the multiples of L^n,"),
        (7, 8, ["IsAdicComplete (Ideal.span {(L : R)}) R", "(m : R) * x = 0 → x = 0"],
         "complete for the L-adic topology and without integer torsion. The poster reads: such as the "
         "product of the p-adic integers over the primes dividing `L`."),
    ],
    ST + "Scaling.TheoremC": [
        (1, 2, ["(K : Level) (w : Weight) (C : AlgebraicPrime → W.Flag Ω) (p : ℕ)",
                "K.Sees w.d → K.Sees C → (∀ v, W.height (C v) = 0) → K.Good p",
                "(∀ v, w.d v ≠ 0 → K.Good v.p ∧ v.p ≠ p)"],
         "For a level `K`, a weight `w` and a family `C` of flags of height 0 over the algebraic primes, both "
         "seen by `K`, and a prime `p` good for `K` and different from the good primes carrying the weight:"),
        (3, 4, ["W.char ω = p → ∀ s > 0, ∀ σ",
                "(W.red ω 0).flag (horizontal W w C (p * s) ((W.frob ω)⁻¹ * σ)) = (W.red ω 0).flag (horizontal W w C s σ)"],
         "at every place ω of prime `p`, the reduction at ω of the horizontal flag at scale p·s, twisted by "
         "the inverse Frobenius at ω, is the reduction of the horizontal flag at scale `s`. Scaling by `p` is "
         "Frobenius, after reduction at `p`."),
    ],
    ST + "Scaling.horizontal": [
        (1, 2, ["(s : ℝ) (σ : GalQ) : W.Flag Ω", "mean W (fun v => w.d (σ⁻¹ • v)) s fun v => C (σ⁻¹ • v)"],
         "The horizontal flag at scale `s` twisted by σ: the mean of the family `C` with the weight `w`, both "
         "moved by σ."),
    ],
    ST + "Scaling.mean": [
        (1, 1, ["((s⁻¹ : ℝ) • (W.hn fun v => ((s * d v : ℝ) • C v)))"],
         "The mean at scale `s` of a family of flags with a density `d`: scale each by s·d(v), apply `hn`, "
         "scale back by 1/s."),
    ],
    GF + "Flag.comp": [
        (1, 3, ["(φ : ℝ → ℝ) (h : Score φ) : Flag α", "ofVar (fun t => y.on {x | t ≤ φ x})"],
         "A flag with its slopes changed by a score φ: at level `t` it is the flag on the set where φ is at "
         "least `t`. The rest is the proofs that this is a flag."),
    ],
    GF + "Flag.Score.memLp": [
        (1, 1, ["MemLp φ 2 y.law"],
         "A theorem: a score is square-integrable under the law of a flag."),
        (2, 3, ["h.growth"],
         "Its proof, from the linear growth of a score. Not read."),
    ],
    GF + "Flag.law_univ": [
        (1, 1, ["y.law.real univ = rk (⊤ : α)"],
         "A theorem: the law of a flag has total mass the rank of the greatest element. The rest of the "
         "line is its proof."),
    ],
    GF + "Flag.ofVar": [
        (1, 2, ["(Y : ℝ → α) (anti : Antitone Y)", "(hX : MemLp X 2 P)",
                "(h : ∀ t, P.real {ω | t ≤ X ω} = rk (Y t))"],
         "A flag from a random variable: a decreasing family `Y` whose ranks are the tail probabilities of a "
         "square-integrable variable `X` on a finite measure space of the right total mass."),
        (3, 5, ["P.map X"],
         "The flag is `Y` with the law of `X`; the rest is proofs. Not read."),
    ],
    GF + "Flag.law": [
        (1, 1, ["Measure ℝ := y.exists_law.choose"],
         "The law of a flag: a measure that the flag's own field says exists, chosen."),
    ],
    GF + "Flag.on": [
        (1, 1, ["if U = ∅ then ⊥ else if BddBelow U then y (sInf U) else ⊤"],
         "The flag on a set `U` of levels: the least element for the empty set, the flag at the infimum of "
         "`U` if there is one, and the greatest element if `U` is unbounded below."),
    ],
    GF + "Flag.Score": [
        (1, 4, ["Monotone φ", "IsClosed {x | t ≤ φ x}", "∃ C D, ∀ x, |φ x| ≤ C * |x| + D"],
         "A score: an increasing function of a real variable whose upper level sets are closed and which "
         "grows at most linearly."),
    ],
    ST + "System.Hom.flag": [
        (1, 1, ["(f : S.Hom T) (y : S.Flag Ω) : T.Flag Ω := flagImage₂ f.sub y"],
         "A flag carried by a homomorphism of systems."),
    ],
    FC + "Flags.flagImage₂": [
        (1, 1, ["if h : ∃ g : Flag.Map L M, ⇑g = f then y.map h.choose else 0"],
         "The image of a flag under a function between lattices: its image if the function is a map of "
         "flags in the sense of `Flag.Map`, and the zero flag if not."),
    ],
    GF + "Flag.instZero": [
        (1, 1, ["Zero (Flag α) := ⟨const 0⟩"],
         "The zero flag: the constant flag of slope 0."),
    ],
    GF + "Flag.const": [
        (1, 1, ["(ind ⊥).comp _ (.const c)"],
         "The constant flag of slope `c`: everything above level `c` is the least element, everything at or "
         "below it the greatest."),
    ],
    GF + "Flag.ind": [
        (1, 3, ["def ind (Y : α) : Flag α", "fun t => if t ≤ 0 then ⊤ else if t ≤ 1 then Y else ⊥"],
         "The indicator flag of an element `Y`: the greatest element up to level 0, `Y` up to level 1, the "
         "least element after. Its slopes are 1 on `Y` and 0 off it."),
        (4, 8, ["split_ifs", "Iic_inter_Ioc_of_le"],
         "The proofs that this is a flag. Not read."),
    ],
    GF + "Flag.Score.const": [
        (1, 1, ["Score fun _ => c"],
         "A theorem: a constant function is a score. The rest of the line is its proof."),
    ],
    GF + "Flag.map": [
        (1, 2, ["def map : Flag β", "fun t => f (y t)", "exists_law_map y f"],
         "The image of a flag under a map of flags `f`: `f` applied at each level, with the proof that a law "
         "exists."),
    ],
    GF + "Flag.IsLaw": [
        (1, 5, ["IsFiniteMeasure μ", "μ.real univ = rk (⊤ : α)", "μ.real (Ici t) = rk (Y t)",
                "MemLp (fun x => x) 2 μ"],
         "A measure on the real numbers is a law of a family `Y`: it is finite, of total mass the rank of the "
         "greatest element, gives the half-line from `t` on the rank of `Y` at `t`, and has a finite second "
         "moment."),
    ],
    GF + "Flag.Map": [
        (1, 6, ["toFun : α → β", "Monotone toFun", "toFun ⊥ = ⊥", "toFun ⊤ = ⊤",
                "rk (toFun b) - rk (toFun a) ≤ C * (rk b - rk a)"],
         "A map of flags between rank lattices: an increasing function keeping the least and greatest "
         "elements that increases rank differences by at most a constant factor."),
    ],
    ST + "Preworld.height": [
        (1, 1, ["∫⁻ t, W.ht (y t)"],
         "The height of a flag: the integral over the levels of the heights of its elements."),
    ],
    ST + "Preworld.frob": [
        (1, 1, ["W.anchor ω * (AlgebraicPrime.base (W.char ω)).frob * (W.anchor ω)⁻¹"],
         "The Frobenius at a place: the Frobenius of the base algebraic prime over the prime of the place, "
         "conjugated by the anchor of the place."),
    ],
    ST + "AlgebraicPrime.frob": [
        (1, 1, ["Classical.epsilon v.IsFrob"],
         "The Frobenius of an algebraic prime: some Galois element that is one, chosen by the axiom of "
         "choice."),
    ],
    ST + "AlgebraicPrime.IsFrob": [
        (1, 1, ["v.p.Prime ∧ ∀ x : Qbar, IsIntegral ℤ x → v.abs (σ x - x ^ v.p) < 1"],
         "σ is a Frobenius at `v`: the prime `p` of `v` is a prime, and σ(x) is congruent to x^p for every "
         "algebraic integer `x`, in the absolute value of `v`."),
    ],
    ST + "AlgebraicPrime.base": [
        (1, 1, ["(exists_over p).choose"],
         "The base algebraic prime over `p`: one that the theorem `exists_over` gives, chosen."),
    ],
    ST + "AlgebraicPrime.exists_over": [
        (1, 1, ["∃ v : AlgebraicPrime, v.p = if p.Prime then p else 0"],
         "A theorem: there is an algebraic prime over `p` when `p` is prime, and one with prime 0 "
         "otherwise."),
        (2, 7, ["IsAlgClosed.lift"],
         "Its proof, by embedding the algebraic numbers in the p-adic or the complex numbers. Not read."),
    ],
    ST + "Qbar": [
        (1, 1, ["AlgebraicClosure ℚ"],
         "The algebraic numbers: an algebraic closure of ℚ."),
    ],
    ST + "System.Hom": [
        (1, 3, ["structure System.Hom (S T : System)", "sub {Ω : Type} : S.L Ω → T.L Ω", "g.IsSpec ∧ ⇑g = sub"],
         "A homomorphism of systems: for each index set a function between the lattices that is a map of "
         "flags of the kind `IsSpec`,"),
        (4, 5, ["sub (S.map e X) = T.map e (sub X)", "sub (S.inl Ω' X) = T.inl Ω' (sub X)"],
         "commuting with the maps along bijections and with the inclusions in products,"),
        (6, 7, ["GaussianFoundations.rk (T.inl Ω' (sub X) ⊓ T.inr Ω Y) = GaussianFoundations.rk X * GaussianFoundations.rk Y"],
         "making the image of an element independent of everything in the other factor, with the rank the "
         "element had before,"),
        (8, 9, ["IsChart q →", "flagImage₂ sub (S.chart q c) = T.chart q c"],
         "and carrying charts to charts."),
    ],
    ST + "Spaces.Flag": [
        (1, 1, ["GaussianFoundations.Flag (S.L Ω)"],
         "A flag on the index set Ω: a flag of the lattice `L Ω`."),
    ],
    GF + "Flag": [
        (1, 4, ["structure Flag", "step : ℝ → α", "Antitone step", "∃ μ, Flag.IsLaw step μ"],
         "A flag of a rank lattice: a decreasing family of elements indexed by the real numbers that has a "
         "law. The poster reads: a filtration by slope, with the distribution of its slopes."),
    ],
    ST + "Spaces": [
        (1, 5, ["structure Spaces", "L : Type → Type", "CompleteLattice (L Ω)", "GaussianFoundations.RankLattice (L Ω)",
                "CompleteSpace (L Ω)"],
         "Spaces: for each type Ω a complete lattice `L Ω` with a rank, complete as a metric space;"),
        (6, 8, ["map {Ω Ω' : Type} : Ω ≃ Ω' → L Ω → L Ω'", "inl {Ω : Type} (Ω' : Type) : L Ω → L (Ω × Ω')",
                "chart {Ω ι : Type} : (ι → Setoid Ω) → (ι → ℝ) → GaussianFoundations.Flag (L Ω)"],
         "a map along each bijection, an inclusion into each product, and for a family of partitions of Ω "
         "with real weights a flag, its chart."),
    ],
    ST + "Scaling.Level.Sees": [
        (1, 1, ["∀ g ∈ K.H, ∀ x, f (g • x) = f x"],
         "The level `K` sees a function: the function is unchanged by the subgroup of `K`."),
    ],
    ST + "Preworld": [
        (1, 2, ["structure Preworld extends System", "ht {Ω : Type} : L Ω → ℝ≥0∞"],
         "A preworld: a system with a height of each element, possibly infinite;"),
        (3, 6, ["Place : Type 1", "[measureSpace : MeasureSpace Place]", "char : Place → ℕ", "anchor : Place → GalQ"],
         "a measure space of places, each with a natural number, its prime, and a Galois element, its "
         "anchor;"),
        (7, 8, ["R : Place → ℝ → System", "toSystem.Hom (R ω Δ)"],
         "for each place and each real depth a system and a reduction to it;"),
        (9, 9, ["hn {Ω : Type} : (AlgebraicPrime → GaussianFoundations.Flag (L Ω)) → GaussianFoundations.Flag (L Ω)"],
         "and an operation `hn` making one flag from a family of flags over the algebraic primes."),
    ],
    ST + "Scaling.Level.Good": [
        (1, 1, ["p.Prime ∧ 5 ≤ p ∧ p ∉ K.S"],
         "A prime is good for the level: at least 5 and not in its set `S`."),
    ],
    ST + "System": [
        (1, 2, ["structure System extends Spaces", "GaussianFoundations.rk (⊤ : L Ω) = 1"],
         "A system: spaces in which the greatest element has rank 1, with these axioms for finite nonempty "
         "index sets."),
        (3, 11, ["g.IsEmb ∧ ⇑g = map e", "map (e.trans f) X = map f (map e X)", "g.IsEmb ∧ ⇑g = inl Ω'",
                 "map (.prodAssoc Ω Ω' Ω'') (inl Ω'' (inl Ω' X)) = inl (Ω' × Ω'') X",
                 "map (.prodPUnit Ω) (inl Unit X) = X"],
         "The maps along bijections and the inclusions in products are embeddings; the maps compose; "
         "inclusions commute with maps, are associative, and including into a product with one point "
         "changes nothing."),
        (12, 15, ["GaussianFoundations.rk (ev A) = (gauss q).real A", "ev (A ∪ B) = ev A ⊔ ev B ∧ ev (A ∩ B) = ev A ⊓ ev B",
                  "(chart q c) t = ev {g | t ≤ c ⬝ᵥ g}"],
         "A chart is Gaussian: its partitions give events, elements of the lattice for measurable sets of "
         "real vectors, with rank the measure `gauss q` of the set, unions and intersections going to joins "
         "and meets; and the chart with weights `c` at level `t` is the event that the weighted sum is at "
         "least `t`."),
        (16, 18, ["(∀ (t : ℝ) x y, (∀ k, t ≤ c k → q k x y) ↔ ∀ k, t ≤ c' k → q' k x y)", "chart q c = chart q' c'"],
         "Two charts whose partitions, cut at every level, relate the same points are equal."),
        (19, 20, ["dist (toSpaces.read q) (toSpaces.read q') ≤ 10000 * √(2 * ent (q ⊓ q') - ent q - ent q')"],
         "The readings of two equipartitions are within 10000 times the square root of an entropy defect of "
         "each other."),
        (21, 26, ["toSpaces.move e (chart q c) = chart (fun k => (q k).comap e.symm) c",
                  "toSpaces.oplus (chart q c) (chart q' c') ="],
         "Moving a chart moves its partitions, and the sum of two charts is the chart of the two families "
         "of partitions pulled back to the product."),
    ],
    ST + "AlgebraicPrime": [
        (1, 3, ["structure AlgebraicPrime", "p : ℕ", "abs : AbsoluteValue Qbar ℝ"],
         "An algebraic prime: a natural number `p` and an absolute value on the algebraic numbers,"),
        (4, 5, ["(p = 0 ∧ ∃ σ : Qbar →+* ℂ, ∀ x, abs x = ‖σ x‖)", "(σ : Qbar →+* ℂ_[p]), ∀ x, abs x = ‖σ x‖"],
         "which comes from an embedding in the complex numbers when `p` is 0, and from an embedding in the "
         "completed algebraic closure of the p-adic numbers when `p` is prime. A place of the algebraic "
         "numbers."),
    ],
    ST + "GalQ": [
        (1, 1, ["Gal(AlgebraicClosure ℚ/ℚ)"],
         "The absolute Galois group of ℚ."),
    ],
    ST + "Scaling.Level": [
        (1, 4, ["H : OpenNormalSubgroup GalQ", "S : Finset ℕ", "v.p ∉ S → v.IsInertia σ → σ ∈ H"],
         "A level: an open normal subgroup of the Galois group and a finite set of primes outside which "
         "inertia lies in it. A finite Galois extension of ℚ with a set containing its ramified primes."),
    ],
    ST + "Weight": [
        (1, 5, ["d : AlgebraicPrime → ℝ", "0 ≤ d v", "AlgebraicPrime.Simple d", "∫ v, d v = 1"],
         "A weight: a function on the algebraic primes that is not negative, simple in the sense of "
         "`Simple`, and of integral 1."),
    ],
    ST + "HeightedPlaceSystem.In": [
        (1, 3, ["extends 𝒲.toSystem.In L", "𝒲.ht X = extendedHeight (sub X)",
                "GaussianFoundations.Flag.map (𝒲.hn C) sub = Z.hn fun v => GaussianFoundations.Flag.map (C v) sub"],
         "A realisation of the heighted place system 𝒲 in sites `S`: its system sits in the world `L` by a "
         "map `sub`, under which its height is the extended height and its `hn` is the `hn` of the zones;"),
        (4, 9, ["place : ModelOverPrimes.Site S × GalQ → 𝒲.Place", "MeasurePreserving place (volume.prod haar) volume",
                "Function.Surjective place", "site (place x) = x.1"],
         "its places are the pairs of a site and a Galois element, by a measure-preserving map onto them, "
         "with a measure-preserving map back to the sites;"),
        (10, 12, ["𝒲.char ω = (site ω).pri.p", "𝒲.pri ω = (site ω).pri",
                  "e ((𝒲.red ω Δ).sub X) = (site ω).red Δ (sub X)"],
         "and the prime, the algebraic prime and the reductions at a place are those of its site."),
    ],
    ST + "Statement.RepresentationHasShtuka": [
        (1, 3, ["(ℓ : ℕ) [Fact ℓ.Prime] (K : Type) [Field K] [NumberField K]", "[FiniteDimensional ℚ_[ℓ] V]",
                "(ρ : Representation ℚ_[ℓ] (NumberFieldGaloisGroup K) V)", "IsNumberFieldGaloisRepresentation ρ",
                "ρ.IsSemisimpleRepresentation"],
         "For every prime ℓ, number field `K` and representation ρ of its absolute Galois group on a nonzero "
         "finite-dimensional ℓ-adic vector space, continuous, unramified almost everywhere and semisimple, "
         "and real numbers `C` and θ, θ not negative:"),
        (4, 4, ["∀ᶠ u : Place K in cofinite", "SmallTrace (ρ σ) (C * (ResidueFieldSize u : ℝ) ^ θ)"],
         "if at all but finitely many places the trace of every Frobenius is an integer of absolute value at "
         "most C·(Nu)^θ,"),
        (5, 6, ["(tr : Spanned ρ →ₗ[ℤ_[ℓ]] ℤ_[ℓ])", "(Z : ℝ → W.Boxes ℤ_[ℓ] (Spanned ρ))",
                "tr x = LinearMap.trace ℚ_[ℓ] V x.1", "ShtukaOf W ρ θ tr Z I s"],
         "then on the algebra spanned by ρ over the ℓ-adic integers, with its trace, there are boxes `Z`, one "
         "set for each real scale, that are a shtuka of ρ along every index and every family of positive "
         "scales."),
    ],
    ST + "Statement.ShtukaOf": [
        (1, 3, ["structure ShtukaOf (θ : ℝ)", "(s : I → ℝ) : Prop where", "W.LowLattice (Z ∘ s) s"],
         "The boxes `Z` are a shtuka of ρ with exponent θ along the index `I` at the scales s_i: they are a "
         "low lattice;"),
        (4, 5, ["I.HasSize m 0", "(W.generic I).Same (fun i => Z (m i * s i) (n i) (t i)) fun i => Z (s i) (n i) (t i)"],
         "changing the scales by factors of size 0 gives the same boxes in the generic fibre;"),
        (6, 6, ["FrobAt W ρ ω F → (W.fibre I ω Δ).IsLattice (Z ∘ s)"],
         "they are a lattice in the fibre, at every family of depths Δ, at places with Frobenius elements `F`;"),
        (7, 11, ["let s' i := (W.char (ω i) : ℝ) ^ j i * s i", "LinearMap.mulLeftRight",
                 "(W.fibre I ω s).Bdd (Z ∘ s') (Z ∘ s) (fun i => conj (F i ^ j i)) 0"],
         "conjugation by a power of Frobenius is bounded with exponent 0, in both directions, between the "
         "boxes at scale `s` and those at `s` times that power of the prime: Frobenius is scaling by `p`;"),
        (12, 12, ["(W.fibre I ω s).Vec (Z ∘ s) (fun i => matrixOf ρ (F i)) (θ * a)"],
         "at primes, the Frobenius itself is a vector of the boxes with exponent θ times the size of the "
         "prime: it is short;"),
        (13, 15, ["W.LowLattice Y s →", "(W.generic I).Same (fun i => Z (s i) (n i) (t i)) fun i => Y i (n i) (t i)"],
         "any low lattice in which Frobenius is as short is the same as `Z`: the shtuka is unique;"),
        (16, 18, ["φ.Vec (Z ∘ s) 1 0", "φ.Vec (Z ∘ s) (x * y) (a + b)",
                  "φ.Bdd (Z ∘ s) (fun _ => W.β ℤ_[ℓ]) (fun i => tr ∘ₗ .mulRight ℤ_[ℓ] (x i)) a"],
         "and at primes the vectors form a filtered algebra: 1 has exponent 0, exponents add under products, "
         "and `x` is a vector with exponent `a` exactly when the trace form against `x` is bounded with "
         "exponent `a` to the standard boxes."),
    ],
    ST + "Spaces.Boxes": [
        (1, 1, ["∀ n : ℕ, ℕ → S.Flag (Res R M n)"],
         "Boxes on a module `M`: for each modulus `n` and each level `t`, a flag on the residues of `M` modulo "
         "L^n."),
    ],
    WS + "IsFrobeniusAt": [
        (1, 2, ["∃ P : Ideal (𝓞 (AlgebraicClosure K))", "P.IsPrime ∧ P.LiesOver v.asIdeal",
                "σ • x - x ^ ResidueFieldSize v ∈ P"],
         "σ is a Frobenius at the place `v`: for some prime of the algebraic integers over `v`, σ(x) is "
         "congruent to x^(Nv) for every algebraic integer `x`."),
    ],
    ST + "Statement.Spanned": [
        (1, 1, ["Subalgebra ℤ_[ℓ] (Module.End ℚ_[ℓ] V) := Algebra.adjoin ℤ_[ℓ] (.range ρ)"],
         "The algebra spanned by ρ: the subalgebra over the ℓ-adic integers of the endomorphisms of `V` "
         "generated by the image of ρ."),
    ],
    WS + "ResidueFieldSize": [
        (1, 1, ["Ideal.absNorm v.asIdeal"],
         "The number of elements of the residue field at `v`."),
    ],
    WS + "IsNumberFieldGaloisRepresentation": [
        (1, 3, ["IsContinuous ρ", "∀ᶠ v : Place K in cofinite, ∀ σ, IsInertiaAt v σ → ρ σ = 1"],
         "A Galois representation of a number field: continuous, and unramified at all but finitely many "
         "places."),
    ],
    WS + "SmallTrace": [
        (1, 1, ["∃ a : ℤ, LinearMap.trace k V g = a ∧ |(a : ℝ)| ≤ r"],
         "An endomorphism has small trace: its trace is an integer of absolute value at most `r`."),
    ],
    WS + "NumberFieldGaloisGroup": [
        (1, 1, ["Gal(AlgebraicClosure K/K)"],
         "The absolute Galois group of `K`."),
    ],
    WS + "Place": [
        (1, 1, ["IsDedekindDomain.HeightOneSpectrum (𝓞 K)"],
         "The finite places of `K`."),
    ],
    ST + "ModelOverPrimes.Zones.D": [
        (1, 2, ["PrimeDivisors L Nat.Primes", "Z.div (oneOver (natOf r))"],
         "The prime divisors of the zones `Z`: for each prime number, the divisor of the indicator of the "
         "algebraic primes over its label; with the proofs of the axioms of prime divisors."),
    ],
    GF + "ddeg": [
        (1, 1, ["L.Div →ₗ[ℝ] ℝ := (Degrees.divisors L).degree"],
         "The degree of a divisor of `L`."),
    ],
    GF + "Lin.Div": [
        (1, 1, ["(Degrees.divisors L).group"],
         "The divisors of `L`: the group its degrees come with."),
    ],
    GF + "Divisors": [
        (1, 3, ["structure Divisors", "P : Type", "group : Submodule ℝ (P → ℝ)"],
         "Divisors: a set `P` of points and a real vector space of real functions on it,"),
        (4, 6, ["D ⊔ E ∈ group", "degree : group →ₗ[ℝ] ℝ", "0 ≤ D → 0 ≤ degree D"],
         "closed under pointwise maximum, with a linear degree that is not negative on divisors that are "
         "not negative."),
    ],
    ST + "ModelOverPrimes.Zones": [
        (1, 2, ["structure Zones (L : Lin) [GaussianFoundations.World L]", "div : (AlgebraicPrime → ℝ) → L.Div"],
         "Zones on a world: a divisor for each real function on the algebraic primes,"),
        (3, 6, ["div (f + g) = div f + div g", "div (c • f) = c • div f", "div (f ⊓ g) = div f ⊓ div g",
                "ddeg (div f) = ∫ u, f u"],
         "additive, homogeneous and respecting meets on simple functions, with the degree of the divisor of "
         "`f` equal to the integral of `f`."),
    ],
    ST + "ModelOverPrimes.oneOver": [
        (1, 1, ["{u : AlgebraicPrime | u.p = p}.indicator 1"],
         "The indicator of the algebraic primes over `p`."),
    ],
    ST + "ModelOverPrimes.natOf": [
        (1, 1, ["Nat.Primes → ℕ := exists_label.choose"],
         "The label of a prime number: a natural number, by a labelling the theorem `exists_label` gives, "
         "chosen."),
    ],
    ST + "ModelOverPrimes.exists_label": [
        (1, 1, ["Function.Injective e ∧ Set.range e = {p | p = 0 ∨ p.Prime}"],
         "A theorem: the prime numbers can be labelled, one to one, by the natural numbers that are 0 or "
         "prime. So one prime number stands for the infinite place."),
        (2, 5, ["nonempty_equiv_of_countable"],
         "Its proof: both sets are countably infinite. Not read."),
    ],
    ST + "ModelOverPrimes.Sites": [
        (1, 5, ["good : Set (PrimePlace L)", "MeasurableSet good", "∀ᵐ ω ∂allPlaces D, ω ∈ good",
                "ω ∈ good → LiesOver D ω.1 ω.2"],
         "Sites: a measurable set of good prime places, of full measure among all of them, each lying over "
         "its prime divisor."),
    ],
    GF + "PrimeDivisors": [
        (1, 5, ["div : P → L.Div", "0 ≤ div p", "ddeg (div p) = 1", "p ≠ q → div p ⊓ div q = 0"],
         "Prime divisors indexed by a set `P`: a divisor for each member, not negative, of degree 1, and "
         "with zero meet for different members."),
    ],
    ST + "Positive.Motive.IsPositive": [
        (1, 2, ["(v : Spot) (x : I → m.O) (q : I → ℤ)", "m.Fixed W v x q → ∀ᶠ i in I.𝒰, 0 ≤ q i"],
         "The motive `m` is positive for `W`: whenever a family `x` of elements of its algebra and a family "
         "`q` of integers are fixed at a spot `v`, the q_i are eventually not negative."),
    ],
    ST + "Positive.Motive.Fixed": [
        (1, 4, ["v.p.Prime", "v.p ∉ m.V.S", "v.frob ∈ m.V.G"],
         "`x` and `q` are fixed at the spot `v`: the prime of `v` is a prime, unramified for the motive, with "
         "Frobenius in its group;"),
        (5, 5, ["Commute (m.V.ρ v.frob) (x i)"],
         "the x_i eventually commute with the Frobenius at `v`;"),
        (6, 7, ["I.nearly fun _ => W.anchored m.V.G v", "(W.fibre I ω 0).Vec (Shtuka.Z W (fun _ => m.V) 1)"],
         "at nearly all places anchored at `v`, the conjugates of the x_i are vectors of the shtuka of the "
         "motive with exponent 0;"),
        (8, 9, ["I.Negligible fun i => q i", "m.tr (m.d (x i) * x i) - q i ∈ mults ℤ_[2] ℤ_[2] (n i)"],
         "the q_i are negligible, and tr(d(x_i)·x_i) is congruent to q_i modulo 2^n for every modulus `n`. "
         "So positivity says: the trace form x ↦ tr(d(x)·x) is not negative on such `x`."),
    ],
    ST + "Index": [
        (1, 6, ["carrier : Type", "𝒰 : Ultrafilter carrier", "U : carrier → ℝ", "1 ≤ U i", "Tendsto U 𝒰 atTop"],
         "An index: a set with an ultrafilter and a real scale `U`, at least 1, tending to infinity along "
         "the ultrafilter."),
    ],
    ST + "Spot": [
        (1, 3, ["p : ℕ", "g : GalQ"],
         "A spot: a natural number and an element of the absolute Galois group of ℚ."),
    ],
    "AbelianMotives.Base": [
        (1, 5, ["structure Base", "L₀ : Lin", "[baseModelZero : World L₀]", "[places₀ : Places L₀]"],
         "A base. A first world `L₀` with sheaves and places;"),
        (6, 12, ["Θ : Integers.Theta L₀", "F : Motives.Frobenii Θ.primes", "Z : Flow",
                 "E : SlidingFunctions.Extension Θ F Z", "SlidingFunctions.HasPackets (ground.tower E)"],
         "on it a `Theta`, Frobenii for its primes, a ground and a spread; a flow `Z` and an extension `E` of "
         "all this by the flow, whose tower has packets;"),
        (13, 17, ["L : Lin", "[world : World L]", "R : Integers.Realisation E.toCover L"],
         "a second world `L` with sheaves and places, and a realisation in it of the cover that `E` gives;"),
        (18, 20, ["zones : Zones L", "mx : Mx zones", "tied : Tied zones R.curve E.galois"],
         "and zones on `L`, with a structure `Mx` on the zones and a structure `Tied` binding them to the "
         "curve of the realisation and the Galois side of `E`. All but `Lin`, `World`, `Sheaves`, `Places`, "
         "`Theta`, `Flow` and `Zones` are declared outside what is quoted and are read as names."),
    ],
    ST + "HeightedPlaceSystem": [
        (1, 1, ["structure HeightedPlaceSystem extends Preworld"],
         "A heighted place system: a preworld with the axioms that follow, for finite nonempty index sets."),
        (2, 10, ["ht (⊥ : L Ω) = 0", "ht (X ⊓ Y) + ht (X ⊔ Y) ≤ ht X + ht Y", "LowerSemicontinuous",
                 "Dense {X : L Ω | ht X ≠ ∞}", "ht (map e X) = ht X", "ht (Ω := Ω) ((chart q c) t) = 0"],
         "The height is 0 at the least and greatest elements, submodular, lower semicontinuous, finite on a "
         "dense set, unchanged by the maps along bijections and the inclusions, and 0 on every element of a "
         "chart."),
        (11, 12, ["MeasurePreserving (fun ω => (char ω, anchor ω)) volume (countPrimes.prod haar)",
                  "char ω = 0 ∨ (char ω).Prime"],
         "The prime and the anchor of a place are distributed as counting measure on the primes and 0 "
         "times Haar measure on the Galois group."),
        (13, 21, ["Measurable fun x : Place × ℝ => toPreworld.meet x.1 x.2 X Y", "Antitone fun Δ => toPreworld.meet ω Δ X Y",
                  "ht X = 0 → ht Y = 0 →", "≤ ht X + ht Y"],
         "The rank of the meet of two elements after reduction at a place to depth Δ is measurable, decreasing"
         " in Δ, at every depth not above 0 equal to its limit as the depth decreases to 0 (so the same at all"
         " those depths), equal to the rank of the meet for elements of height 0; and the integral over the "
         "places of depth times its excess over the rank of the meet is at most the sum of the two heights. "
         "The poster reads the last as a product formula in the form of an inequality."),
        (22, 29, ["exact : toSpaces.Exact", "Δ ≤ 0 → (R ω Δ).Exact", "(𝒰 : Ultrafilter I)", "≤ ε"],
         "The system is exact, its reductions to depths not above 0 are exact, and along any ultrafilter "
         "the reductions are asymptotically exact: the axiom that makes `fibre` a fibre."),
        (30, 40, ["hn (fun v => toSpaces.move e (C v)) = toSpaces.move e (hn C)", "(∀ v, C v ≤ C' v) → hn C ≤ hn C'",
                  "GaussianFoundations.Flag.mean (hn C) = ∫ v, GaussianFoundations.Flag.mean (C v)",
                  "hn (fun v => toSpaces.oplus (C v) (C' v)) = toSpaces.oplus (hn C) (hn C')",
                  "hn (fun v => chart q (c v)) = chart q fun k => ∫ v, c v k"],
         "On simple families, `hn` commutes with moves, is increasing, has mean the integral of the means, "
         "turns shifts into the integral of the shifts, commutes with sums, and on charts integrates the "
         "weights. It behaves as an integral over the algebraic primes."),
        (41, 44, ["GaussianFoundations.Flag.pair (hn C) z) ≤ toPreworld.height z",
                  "toPreworld.height (hn C) ≤ .ofReal (4 * (∫ v, b v) ^ 2)"],
         "Two bounds by heights: the pairing of `hn C` with a flag `z` falls short of the integral of the "
         "pairings by at most the height of `z`; and for families bounded by `b`, the height of `hn C` is at "
         "most 4 times the square of the integral of `b`."),
        (45, 55, ["dist₁ (hn C) (hn C') ≤ 100 * √((∫ v, b v) * ∫ ω,", "(Finset.range n).sup P = ⊤",
                  "‖hn C‖ ^ 2 ≤ ‖hn C'‖ ^ 2 + 1000 * (∫ v, b v) * √((∫ v, b v) * ∫ ω,", "gradedFlagDist n"],
         "Two bounds through the places: the distance between `hn C` and `hn C'` is controlled by the "
         "integral over the places of the distance of the reductions at the prime of the place; and for "
         "`C'` graded by a splitting into pieces of height 0, the square norm of `hn C` exceeds that of "
         "`hn C'` by at most a multiple of a graded distance of the reductions. The poster can say their form "
         "and not what they are for."),
        (56, 57, ["(p : Formula (L Ω)) (Δ : ℝ)", "Measurable fun ω => GaussianFoundations.rk (p.eval (red ω Δ).sub)"],
         "The rank of a lattice formula evaluated after reduction is a measurable function of the place."),
    ],
    ST + "NoisesExist": [
        (1, 2, ["class NoisesExist : Prop", "(φ : Fibre I S) : Nonempty (Noises φ)"],
         "Noises exist: every fibre has a structure of noises. In `Shtukas` this is asserted, not assumed."),
    ],
    ST + "Positive.Motive": [
        (1, 6, ["structure Motive", "O : Type", "[algebra : Algebra ℤ_[2] O]", "V : GalRep ℤ_[2] O",
                "tr : O →ₗ[ℤ_[2]] ℤ_[2]"],
         "A positive motive, as data: an algebra `O` over the 2-adic integers, a Galois representation `V` "
         "with values in it, and a linear form `tr`;"),
        (7, 8, ["Shtuka.Small (fun _ : I => V) tr", "(ι x).trace = tr x"],
         "the constant family `V` is small along every index, and `tr` is the trace of a representation of "
         "`O` by 2-adic matrices;"),
        (9, 12, ["d (d x) = x", "d (x * y) = d y * d x", "tr (d x) = tr x"],
         "an involution `d` of `O` that reverses products and keeps the trace;"),
        (13, 14, ["∃ c : ℤ_[2], V.ρ g * d (V.ρ g) = c • 1", "V.ρ v.frob * d (V.ρ v.frob) = (v.p : O) ^ 2"],
         "ρ(g)·d(ρ(g)) is a scalar for `g` in the group, and is p² at the Frobenius of an unramified prime "
         "`p`: ρ is a similitude for `d`, with multiplier p² at Frobenius;"),
        (15, 16, ["tr (V.ρ v.frob) = u ∧ |(u : ℝ)| ≤ C * v.p"],
         "and the trace of Frobenius at large unramified primes is an integer of absolute value at most "
         "C·p."),
    ],
}


def build():
    return interpreting.build(types.SimpleNamespace(
        ID=ID, GATE=GATE, COUNTS=COUNTS, READ_IN=READ_IN, STATEMENTS=STATEMENTS, SUMMARY=SUMMARY, READING=READING))
