"""T46 — A statement interpreted: `EF.heads`, each declaration beside a reading.

The gate is stated in 132 declarations, which T36 quotes. Here each is set beside what it says in ordinary
mathematical words. The readings (`READING`) and the cards (`SUMMARY`) are this poster's own; the build checks
only that each reading is still tied to the text it reads (`interpreting.py`)."""
import types

import interpreting

ID, SLUG = "T46", "meant-heads"
GATE = "ArtinAllFields.EF.heads"

# What the files say: the declarations quoted, their lines, those read on another poster, the readings; and
# for the gate and each declaration read here its file, line, lines and sha256[:12]. A change means: re-read.
COUNTS = (132, 347, 0, 189)
READ_IN = {}
STATEMENTS = {'ArtinAllFields.EF.heads': ('ArtinConjecture/AllFields/EveryField/Main.lean', 19, 1, 'b5842b5595ba'),
 'ArtinGalois.Head.Main': ('ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean',
                           15,
                           5,
                           '6a1a6c4ac88c'),
 'LocalCorrespondence.LLC': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             213,
                             4,
                             'f2a52c3b5e87'),
 'LocalCorrespondence.HenniartUniqueness': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                            201,
                                            6,
                                            'b02af88664b5'),
 'LocalCorrespondence.HasLocalLAndEpsilonFactors': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                    159,
                                                    6,
                                                    '78f928bd80db'),
 'LocalCorrespondence.RankinSelbergIntegralLowerRank': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                        145,
                                                        3,
                                                        'e27453decbeb'),
 'LocalCorrespondence.iwasawaIntegral₂': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                          140,
                                          2,
                                          'f7ee6cf7aefa'),
 'LocalCorrespondence.LF.instMeasurableSpaceSubtypeGeneralLinearGroupFinAdicCompletionRingOfIntegersFVMemSubgroupKO': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                                                                                       21,
                                                                                                                       1,
                                                                                                                       '4d05ec97b0f9'),
 'RamanujanSelberg.KO': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 58, 2, '9bfd8f686421'),
 'LocalCorrespondence.blk': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             142,
                             3,
                             '3c22c5131e69'),
 'LocalCorrespondence.ev': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                            125,
                            2,
                            '2f67cbe4ed62'),
 'LocalCorrespondence.RankinSelbergIntegralEqualRank': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                        148,
                                                        2,
                                                        'b390b40145db'),
 'LocalCorrespondence.Irr.Wh': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                108,
                                3,
                                '70841ae7d0c4'),
 'LocalCorrespondence.hat': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             150,
                             1,
                             '6f77d42081a3'),
 'LocalCorrespondence.partialLongWeylTranslate': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                  151,
                                                  2,
                                                  'c8d075a64d31'),
 'LocalCorrespondence.tilde': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               127,
                               1,
                               '740651c02352'),
 'LocalCorrespondence.HasLocalFactors': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                         156,
                                         3,
                                         'fe42e44408c6'),
 'LocalCorrespondence.Quot': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                              153,
                              3,
                              'e8a1e6b81800'),
 'LocalCorrespondence.WD.eps': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                82,
                                2,
                                '413e46008d5b'),
 'LocalCorrespondence.WD.inv': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                74,
                                1,
                                '37cc6d9506f2'),
 'LocalCorrespondence.LF.nrm': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                26,
                                1,
                                'e1ea2a1e4e0e'),
 'LocalCorrespondence.Irr.SC': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                106,
                                2,
                                '81e49bdd6c31'),
 'RamanujanSelberg.uni': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 23, 2, 'f54e27ef2891'),
 'RamanujanSelberg.blk': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 18, 2, 'dc7f5c8034c3'),
 'RamanujanSelberg.Blk': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 17, 1, '8c2765158ce7'),
 'LocalCorrespondence.WD.WeilDeligneLFactorInv': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                  80,
                                                  1,
                                                  '65816682e5a4'),
 'LocalCorrespondence.WD.inertiaInvariantsKerMonodromy': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                          75,
                                                          1,
                                                          '0022e98638ab'),
 'LocalCorrespondence.detOn': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               78,
                               2,
                               '21ccdae1c4b3'),
 'LocalCorrespondence.Irr.IsCentralCharacter': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                105,
                                                1,
                                                'e4237aef76e6'),
 'LocalCorrespondence.WD.IsTensorProductWD': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                              54,
                                              3,
                                              'c2d26aac1cbb'),
 'LocalCorrespondence.WD.IsDual': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                   61,
                                   2,
                                   'aa3a0d684f3a'),
 'LocalCorrespondence.WD.Irr': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                49,
                                1,
                                '623984f997f4'),
 'LocalCorrespondence.Natural': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                 207,
                                 6,
                                 '0dbba779725c'),
 'LocalCorrespondence.WD.IsRes': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                  68,
                                  2,
                                  '5106cfcb1e4a'),
 'LocalCorrespondence.Ext.deg': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                 35,
                                 1,
                                 'caf84992f8b4'),
 'LocalCorrespondence.Ext.nm': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                36,
                                1,
                                '70d94561550d'),
 'LocalCorrespondence.LF.G': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                              18,
                              1,
                              '1fd570c2375d'),
 'LocalCorrespondence.LocalDataNonempty': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                           196,
                                           4,
                                           '5365cc7053a0'),
 'LocalCorrespondence.Ext.Im': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                38,
                                1,
                                '97bb9d582749'),
 'LocalCorrespondence.Ext.Over': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                  194,
                                  2,
                                  '7ea82f4db59d'),
 'LocalCorrespondence.LF.deg': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                25,
                                1,
                                '35cfbb50cbc7'),
 'LocalCorrespondence.WD.Iso': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                53,
                                1,
                                '0158ec6c75bf'),
 'LocalCorrespondence.WD.tr': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               48,
                               1,
                               'd515edf0ec1a'),
 'LocalCorrespondence.Mat': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             13,
                             1,
                             '8fbf265f93a3'),
 'LocalCorrespondence.All': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             190,
                             3,
                             '5da54231082a'),
 'LocalCorrespondence.Ext': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             29,
                             5,
                             'ca2330a73294'),
 'LocalCorrespondence.Ms': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                            128,
                            11,
                            '29f1d3a4ff07'),
 'AutomorphicRepresentation.WellDefined': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                           105,
                                           3,
                                           '87203345ee81'),
 'AutomorphicRepresentation.Rep.Rec': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                       25,
                                       1,
                                       'dcc171836f13'),
 'AutomorphicRepresentation.Rep.RecFin': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                          23,
                                          2,
                                          'b3e590ce9716'),
 'AutomorphicRepresentation.Rep.Loc': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                       50,
                                       2,
                                       '25db55449152'),
 'RamanujanSelberg.finitePlaceEmbedding': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean',
                                           52,
                                           6,
                                           '4d550cf1a94f'),
 'AutomorphicRepresentation.Rep.RecAt': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                         16,
                                         4,
                                         '468e850b475b'),
 'AutomorphicRepresentation.Rep.Receives': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                            52,
                                            3,
                                            'bbe3f42dd401'),
 'ArchimedeanLanglandsParameter.IsRealParameterOf': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                     40,
                                                     6,
                                                     '2f05630552f7'),
 'ArchimedeanLanglandsParameter.IsOrderedWeightBasis': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                        25,
                                                        2,
                                                        '8a9a2a59350b'),
 'ArchimedeanLanglandsParameter.principalSeries': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                   30,
                                                   4,
                                                   '7a814807b32c'),
 'RamanujanSelberg.SmoothAt': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean',
                               82,
                               2,
                               'f51562835318'),
 'ArchimedeanLanglandsParameter.DiscreteSeriesBlockCondition': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                                34,
                                                                3,
                                                                '1e5d34f77f77'),
 'ArchimedeanLanglandsParameter.realQuasiCharacter': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                      24,
                                                      1,
                                                      'b70f6247e516'),
 'RamanujanSelberg.infinitePlaceEmbedding': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean',
                                             76,
                                             5,
                                             'a594f39c124f'),
 'ArchimedeanLanglandsParameter.IsComplexParameterOf': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                        38,
                                                        2,
                                                        '7fc31254faed'),
 'ArchimedeanLanglandsParameter.complexQuasiCharacter': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                                         23,
                                                         1,
                                                         '6655c0d0823e'),
 'AutomorphicRepresentation.Rep.Cuspidal': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                            47,
                                            1,
                                            '1ad967afd76f'),
 'AutomorphicRepresentation.HasVanishingConstantTerms': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                         31,
                                                         4,
                                                         '1d0c9bd76faa'),
 'RamanujanSelberg.instMeasurableSpaceForallBlkAd': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean',
                                                     35,
                                                     1,
                                                     '499284ab9b4d'),
 'AutomorphicRepresentation.AdelicFunction': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                              11,
                                              1,
                                              'bc25c8f02748'),
 'RamanujanSelberg.G': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 34, 1, '4fdf7d8babec'),
 'AutomorphicRepresentation.Rep.HasCentralExponent₃': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                       49,
                                                       1,
                                                       'eec090b260ed'),
 'AutomorphicRepresentation.adelicAbs': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                         25,
                                         1,
                                         '8f220fb3c009'),
 'LocalCorrespondence.lf': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                            193,
                            1,
                            '1fcc238a855e'),
 'ArchimedeanLanglandsParameter.W': ('Functoriality/Statements/ArchimedeanParameters/Statement.lean',
                                     8,
                                     2,
                                     '4516559983e0'),
 'RamanujanSelberg.Pl': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 33, 1, '20193e61db64'),
 'ArtinGalois.Head.ArtinAll': ('ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean',
                               9,
                               3,
                               '29abeb7aa527'),
 'ArtinSatoTate.IsArtinLFunction': ('Functoriality/SmallRank/Statements/ArtinConjecture/Statement.lean',
                                    25,
                                    3,
                                    'c322d5354fd4'),
 'ArtinSatoTate.FrobAt.euler': ('Functoriality/SmallRank/Statements/ArtinConjecture/Statement.lean',
                                19,
                                5,
                                'f39370aabff4'),
 'ArtinSatoTate.FrobAt': ('Functoriality/SmallRank/Statements/ArtinConjecture/Statement.lean',
                          12,
                          6,
                          '7a50204eed60'),
 'ArtinSatoTate.rep': ('Functoriality/SmallRank/Statements/ArtinConjecture/Statement.lean',
                       8,
                       2,
                       '2245e4b75bc5'),
 'ArtinGalois.Head.DedekindAll': ('ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean',
                                  12,
                                  2,
                                  '67cbe469b705'),
 'ArtinAllFields.EF.Head': ('ArtinConjecture/AllFields/EveryField/Statement.lean', 4, 3, '2cf472417cac'),
 'AutomorphicRepresentation.Automorphic': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                           38,
                                           2,
                                           '1ac21007087a'),
 'AutomorphicRepresentation.Fam.IsIsobaricSum': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                                 31,
                                                 1,
                                                 '1774614784a0'),
 'AutomorphicRepresentation.Fam.Sum': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                       28,
                                       3,
                                       '0adae5f353e6'),
 'LocalCorrespondence.WD.IsSum': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                  50,
                                  3,
                                  '50b682425290'),
 'AutomorphicRepresentation.Rep.Quotient': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                            32,
                                            2,
                                            '6d2599924ec6'),
 'AutomorphicRepresentation.Rep.IsoTo': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                         61,
                                         3,
                                         '42783b7b0954'),
 'AutomorphicRepresentation.AtInf': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                     17,
                                     2,
                                     '455cb2a78fba'),
 'AutomorphicRepresentation.jArch': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                     13,
                                     2,
                                     'd85c1f60cc3d'),
 'AutomorphicRepresentation.finiteAdelicInclusion': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                     15,
                                                     1,
                                                     'ecf8b41ecd40'),
 'RamanujanSelberg.emb': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 11, 6, 'c25c6728b196'),
 'RamanujanSelberg.lie': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 84, 2, '105aba443d5e'),
 'AutomorphicRepresentation.FiniteAdeleRingOf': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                 10,
                                                 1,
                                                 '0a5ccf0fd4d3'),
 'AutomorphicRepresentation.InfiniteAdeleSpace': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                  9,
                                                  1,
                                                  '3fcf399c0ead'),
 'AutomorphicRepresentation.UnitaryMatrices': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                               19,
                                               1,
                                               'd5c5208e3f2c'),
 'AutomorphicRepresentation.InInd': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                     75,
                                     3,
                                     'd9331b265007'),
 'AutomorphicRepresentation.AdelicMaximalCompact': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                                    71,
                                                    2,
                                                    'b63574264b29'),
 'AutomorphicRepresentation.SmFin': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                     20,
                                     5,
                                     '7d6a2cbee622'),
 'AutomorphicRepresentation.rho': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                   70,
                                   1,
                                   'ea52d7d2f966'),
 'AutomorphicRepresentation.HasLeviBlocks': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                             67,
                                             3,
                                             '486680e71a0f'),
 'AutomorphicRepresentation.prods': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                     73,
                                     2,
                                     '51d4ef8ee2c7'),
 'AutomorphicRepresentation.IrrSub': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                      37,
                                      2,
                                      '9ef9d689c498'),
 'AutomorphicRepresentation.Stable': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                      35,
                                      2,
                                      '414d861a3438'),
 'AutomorphicRepresentation.Match': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                     34,
                                     1,
                                     '8dd8c30b5975'),
 'AutomorphicRepresentation.Notion': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                      35,
                                      1,
                                      'd174ff214668'),
 'AutomorphicRepresentation.Fam': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                   13,
                                   3,
                                   '5df8636177c7'),
 'AutomorphicRepresentation.Rep': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                   40,
                                   5,
                                   '6c09b35e896d'),
 'AutomorphicRepresentation.Induction': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                         72,
                                         2,
                                         'ab7f585ea40e'),
 'AutomorphicRepresentation.Fam.Ind': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                       49,
                                       6,
                                       '00ba73980376'),
 'LocalCorrespondence.WD.IsInd': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                  70,
                                  4,
                                  'a34e2961a7e8'),
 'AutomorphicRepresentation.BaseChange': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                          74,
                                          2,
                                          'd4cac309c052'),
 'AutomorphicRepresentation.Fam.Res': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                       46,
                                       3,
                                       '01a044beec8c'),
 'AutomorphicRepresentation.StrongArtin': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                           88,
                                           4,
                                           '809bf97224bd'),
 'AutomorphicRepresentation.Fam.Gal': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Functoriality.lean',
                                       59,
                                       6,
                                       '0ec52f3fc8eb'),
 'AutomorphicRepresentation.Rep.Unitary': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                           48,
                                           1,
                                           '2e21dfa1d58b'),
 'RamanujanSelberg.blockScalarDiagonal': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean',
                                          25,
                                          4,
                                          '37d9d0eea605'),
 'AutomorphicRepresentation.rt': ('Functoriality/Statements/Statements/AutomorphicRepresentations/Defs.lean',
                                  16,
                                  1,
                                  'b0424150658e'),
 'RamanujanSelberg.Ad': ('AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean', 32, 1, 'b27c49b6a909'),
 'ArtinGalois.Head.M': ('ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean',
                        14,
                        1,
                        'be85380617bd'),
 'LocalCorrespondence.IsLocalLanglandsData': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                              200,
                                              1,
                                              'ec23fe65ce5c'),
 'LocalCorrespondence.IsArt': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               86,
                               3,
                               '97bf7cf1ebb1'),
 'LocalCorrespondence.IsLocalLanglandsCorrespondence': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                                        176,
                                                        14,
                                                        '994114e3e246'),
 'LocalCorrespondence.IsEps': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               166,
                               9,
                               '0defaa68d5f9'),
 'LocalCorrespondence.ArtinMapFamily': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                        85,
                                        1,
                                        '9b191c688fbf'),
 'LocalCorrespondence.LF.W': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                              22,
                              2,
                              'e92c2ae3fbbe'),
 'LocalCorrespondence.LF.q': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                              19,
                              1,
                              'a722b26af003'),
 'LocalCorrespondence.LF.Kb': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                               17,
                               1,
                               '8e30b3d47c69'),
 'LocalCorrespondence.LF.K': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                              16,
                              1,
                              'ae10b912e137'),
 'LocalCorrespondence.instFieldF': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                    11,
                                    1,
                                    'f631f4b75e5c'),
 'LocalCorrespondence.LF': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                            6,
                            5,
                            'fc66e54b2f46'),
 'LocalCorrespondence.EpsilonFactorFunction': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                                               81,
                                               1,
                                               'c83d8d82a146'),
 'LocalCorrespondence.Rec': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             175,
                             1,
                             'bfb98ef0e07b'),
 'LocalCorrespondence.Irr': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                             90,
                             7,
                             '34193d80483e'),
 'LocalCorrespondence.WD': ('Reciprocity/RegularWeight/PadicGroups/LocalLanglands/Statement.lean',
                            40,
                            7,
                            '0d8c0d5e5221')}

SUMMARY = [
    ("In a paragraph: the poster's reading", "amber", [
        "The gate asserts two propositions. The first, `ArtinGalois.Head.Main`, has four parts. **`LLC`**: a "
        "local Langlands correspondence for GL_n exists and is unique: an Artin map, an ε-factor and a map `r` "
        "from irreducible smooth representations of GL_n of a local field to Weil–Deligne representations, "
        "with the properties that characterise them. **`ArtinAll`**: the Artin L-function of a nontrivial "
        "irreducible continuous complex representation of a Galois group of a number field is entire. "
        "**`DedekindAll`**: the quotient of the Dedekind zeta functions of an extension of number fields is "
        "entire. **The fourth**, for any such local correspondence: every cuspidal automorphic "
        "representation has Langlands parameters, unique up to isomorphism; and for number fields Galois "
        "over ℚ, every irreducible continuous complex Galois representation comes from a unitary cuspidal "
        "automorphic representation, and automorphic induction and base change exist.",
        "The second, `EF.Head`, says the last three of those for every number field and every extension, "
        "Galois over ℚ or not.",
    ]),
    ("Beside the usual names: the poster's reading", "blue", [
        "As they are usually told: the local Langlands correspondence for GL_n; Artin's conjecture on the "
        "holomorphy of Artin L-functions; Dedekind's conjecture that ζ_F divides ζ_K; the strong Artin "
        "conjecture, that an irreducible Galois representation of dimension N is attached to a cuspidal "
        "automorphic representation of GL_N; base change and automorphic induction for an arbitrary "
        "extension. These sentences are the poster's, from no source read at build time.",
        "**The text has that shape,** and it spells the objects out. A local field is the completion of a "
        "number field at a finite place. The Weil group is a subgroup of the Galois group times ℤ. A "
        "Weil–Deligne representation is a pair of matrices-valued data (ρ, N). An automorphic representation "
        "is a pair of spaces of functions on GL_n of the adeles, one inside the other, with irreducible "
        "quotient. L- and ε-factors of pairs are defined through Rankin–Selberg integrals of Whittaker "
        "functions.",
        "**Where the text is specific.** Langlands parameters at the real and complex places are "
        "representations of a group cut out of the quaternions. \"Comes from\" a Galois representation is "
        "said place by place, at every finite place with `N` = 0 and at every complex embedding.",
        "**What is not said here.** That each of these is the statement a specialist would write. The poster "
        "lays them side by side and no more.",
    ]),
    ("What the poster did not read", "grey", [
        "The statement depends on names that are not among the 132, most of them in fields of structures: "
        "`IsAut` (what makes a function on the adelic group automorphic), `Irr.Iso`, `Irr.Generic`, "
        "`Irr.IsDual`, `Irr.IsDetCharacterTwist`, `IsQuotientOfInduced`, `IsSpecialTwist`, "
        "`IsEssentiallyDiscreteParameter`, `Unif`, `Ext.tr`; and two theorems used inside definitions, `W_le`"
        " in `Fam.Res` and `Fam.Ind` and `blk_mul` in `uni`. Each is read as a name, though what the gate "
        "means depends on what the first ten say.",
        "The library's own definitions are read by their names: adeles, completions, Haar measures, "
        "`dedekindZeta`, `BlockTriangular`, `Representation`.",
        "Several definitions work with integrals and infinite sums without saying that they converge; a "
        "divergent one has the library's default value. The readings say what is written.",
    ]),
]

LC = "LocalCorrespondence."
AR = "AutomorphicRepresentation."
RS = "RamanujanSelberg."
AP = "ArchimedeanLanglandsParameter."

READING = {
    "ArtinAllFields.EF.heads": [
        (1, 1, ["ArtinGalois.Head.Main ∧ EF.Head"],
         "The gate asserts two propositions together, with no hypotheses: `ArtinGalois.Head.Main` and "
         "`EF.Head`."),
    ],
    "ArtinGalois.Head.Main": [
        (1, 1, ["LocalCorrespondence.LLC ∧ ArtinAll ∧ DedekindAll ∧"],
         "Four things. The local Langlands correspondence; Artin's statement for all Galois groups; "
         "Dedekind's statement for all extensions; and"),
        (2, 2, ["LocalCorrespondence.IsLocalLanglandsData a ε rec", "AutomorphicRepresentation.WellDefined rec"],
         "for every Artin map `a`, ε-factor `ε` and local correspondence `rec` that together are local "
         "Langlands data: Langlands parameters of cuspidal representations are well defined;"),
        (3, 3, ["[IsGalois ℚ F]", "AutomorphicRepresentation.StrongArtin F rec (fun _ _ => True)"],
         "for every number field `F` Galois over ℚ, the strong Artin statement holds for `F`, with no extra "
         "condition on the Galois representation;"),
        (4, 5, ["[Algebra F K] [IsGalois ℚ F] [IsGalois ℚ K]", "AutomorphicRepresentation.Induction F rec",
                "AutomorphicRepresentation.BaseChange F rec"],
         "and for every extension `K` of `F`, both Galois over ℚ, automorphic induction from `K` to `F` and "
         "base change from `F` to `K` exist, where a family of parameters counts as automorphic in the sense "
         "of `Automorphic rec M`."),
    ],
    LC + "LLC": [
        (1, 1, ["All ∧ LocalDataNonempty", "∃ a ε r, IsLocalLanglandsData a ε r", "IsArt a → IsArt a' → a = a'"],
         "The local fields are all there and the auxiliary data exist; local Langlands data exist; the Artin "
         "map is unique;"),
        (2, 2, ["IsEps a ε → IsEps a ε'", "ε x D.ψ V.tr = ε' x D.ψ V.tr"],
         "two ε-factors for it agree on every additive character of a measurement datum and every "
         "Weil–Deligne representation;"),
        (3, 3, ["(r x n σ).Iso (r' x n σ)"],
         "two local correspondences send each representation to isomorphic Weil–Deligne representations;"),
        (4, 4, ["HenniartUniqueness a ε r ∧ Natural a ε r"],
         "and every local Langlands datum satisfies Henniart's uniqueness and is natural in the local "
         "field."),
    ],
    LC + "HenniartUniqueness": [
        (1, 1, ["(x : LF)", "(r' : ∀ n, Irr x n → WD x n)"],
         "For one local field `x` and any other assignment `r'` of Weil–Deligne representations to the "
         "irreducible representations of the GL_n of `x`:"),
        (2, 3, ["σ.SC → (r' n σ).Irr", "σ.IsCentralCharacter ω", "((r' 1 σ).ρ w).det = ω (a x w)"],
         "if `r'` sends supercuspidal representations to irreducible ones, and for GL_1 matches the "
         "character through the Artin map,"),
        (4, 5, ["0 < m → m < n → σ.SC → τ.SC", "(r' n σ).IsTensorProductWD (r' m τ) U",
                "HasLocalLAndEpsilonFactors D σ τ"],
         "and for supercuspidal σ of GL_n and τ of GL_m with m below n the pair has the L- and ε-factors of "
         "the tensor product of what `r'` assigns to them,"),
        (6, 6, ["(r' n σ).Iso (r x n σ)"],
         "then `r'` agrees with `r` up to isomorphism on every supercuspidal representation."),
    ],
    LC + "HasLocalLAndEpsilonFactors": [
        (1, 1, ["(σ : Irr x n) (τ : Irr x m) (P Pd ε : ℂ → ℂ)", "τ.IsCentralCharacter ω"],
         "The pair σ, τ has the factors `P`, `Pd` and `ε`, three functions of a complex variable, the first "
         "two being inverse L-factors: for the central character ω of τ,"),
        (2, 3, ["m < n → HasLocalFactors x", "RankinSelbergIntegralLowerRank D 0 W W'",
                "partialLongWeylTranslate m (tilde W)", "ω (-1) ^ (n - 1) * ε s"],
         "when m is below n, the Rankin–Selberg integrals of a Whittaker function of σ against one of τ, "
         "each paired with the integral of the dual functions, have the factors `P`, `Pd` and ω(−1)^(n−1)·ε;"),
        (4, 6, ["(h : n = k + 1) (h' : m = k + 1)", "IsLocallyConstant φ ∧ HasCompactSupport φ",
                "RankinSelbergIntegralEqualRank D (tilde W) (tilde W') (hat D φ)"],
         "and when n and m are equal, the same for the integrals that carry a locally constant function φ "
         "of compact support, paired with those of the dual functions and the Fourier transform of φ."),
    ],
    LC + "RankinSelbergIntegralLowerRank": [
        (1, 3, ["(j : ℕ) (W : x.G n → ℂ) (W' : x.G m → ℂ) (s : ℂ)", "iwasawaIntegral₂ D",
                "ev W (blk n h u)", "(‖h.val.det‖ : ℂ) ^ (s - ((n : ℂ) - m) / 2)"],
         "The Rankin–Selberg integral for m below n, with `j` extra rows: `iwasawaIntegral₂` over `h` (a sum "
         "over diagonal matrices of powers of the uniformiser of integrals over the integral matrices, not an "
         "integral over all of GL_m) of `W` at the block matrix of `h`, integrated over the `j` extra rows "
         "`u`, times `W'` at `h`, times the absolute value of det h to the power s − (n − m)/2."),
    ],
    LC + "iwasawaIntegral₂": [
        (1, 2, ["∑' a : Fin m → ℤ", "(((m : ℤ) - 1 - 2 * i.val) * a i)", "diagonal (fun i => (D.ϖ ^ a i).val) * k.1.val",
                "∂D.dk m"],
         "An integral of a function on GL_m written as a sum: over integer vectors `a`, of a product of "
         "powers of q with exponents (m − 1 − 2i)·a_i, times the integral over the integral matrices `k` of "
         "the function at diag(ϖ^a)·k. The poster reads: the integral over the unipotent matrices' quotient "
         "in Iwasawa coordinates, the powers of q being the modulus."),
    ],
    LC + "LF.instMeasurableSpaceSubtypeGeneralLinearGroupFinAdicCompletionRingOfIntegersFVMemSubgroupKO": [
        (1, 1, ["MeasurableSpace (RamanujanSelberg.KO x.v n) := borel _"],
         "The integral matrices are measured by their Borel sets."),
    ],
    RS + "KO": [
        (1, 2, ["Subgroup (GL (Fin n) (v.adicCompletion F))", "v.adicCompletionIntegers F"],
         "The invertible matrices over the integers of the completion at `v`, inside those over the "
         "completion: the maximal compact subgroup."),
    ],
    LC + "blk": [
        (1, 3, ["(h : x.G m) (u : Fin j × Fin m → x.K)", "h.val ⟨a, ha⟩ ⟨b, hb⟩", "if a = b then 1 else 0"],
         "The `n` by `n` matrix with `h` in the top left `m` by `m` corner, the `j` rows `u` below it in the "
         "first `m` columns, and the identity in the remaining columns."),
    ],
    LC + "ev": [
        (1, 2, ["if h : M.det ≠ 0 then W (GeneralLinearGroup.mkOfDetNeZero M h) else 0"],
         "A function on GL_n at a matrix: its value if the determinant is not 0, and 0 otherwise."),
    ],
    LC + "RankinSelbergIntegralEqualRank": [
        (1, 2, ["(φ : (Fin (n + 1) → x.K) → ℂ)", "W g * W' g * φ (g.val (Fin.last n)) * (‖g.val.det‖ : ℂ) ^ s"],
         "The Rankin–Selberg integral for equal sizes: the integral over `g` of `W`·`W'` times φ at the last "
         "row of `g` times the absolute value of det g to the power s."),
    ],
    LC + "Irr.Wh": [
        (1, 3, ["(ψ : AddChar x.K Circle)", "u.val.BlockTriangular id → (∀ i, u.val i i = 1)",
                "if i.val + 1 = j.val then u.val i j else 0", "W = fun g => Λ (σ.π g a)"],
         "The Whittaker functions of σ for the character ψ: the functions g ↦ Λ(σ(g)a), for a vector `a` and "
         "a linear functional Λ that under an upper triangular `u` with 1 on the diagonal is multiplied by ψ "
         "of the sum of the entries just above the diagonal."),
    ],
    LC + "hat": [
        (1, 1, ["∫ a, φ a * (D.ψ (a ⬝ᵥ b) : ℂ)"],
         "The Fourier transform of φ on the `n`-th power of the field, for the character and the measure of "
         "the datum `D`."),
    ],
    LC + "partialLongWeylTranslate": [
        (1, 2, ["if a.val < m then (if a = b then 1 else 0) else if a.val + b.val + 1 = n + m then 1 else 0"],
         "`W` translated on the right by the permutation matrix that is the identity on the first `m` "
         "coordinates and reverses the others."),
    ],
    LC + "tilde": [
        (1, 1, ["ev W ((g⁻¹).valᵀ.submatrix Fin.rev id)"],
         "The dual function: `W` at the inverse transpose of `g` with its rows reversed."),
    ],
    LC + "HasLocalFactors": [
        (1, 1, ["(𝓘 : Set ((ℂ → ℂ) × (ℂ → ℂ)))", "(P Pd ε : ℂ → ℂ)"],
         "A family 𝓘 of pairs of functions of `s`, an integral and its dual, has the factors `P`, `Pd`, `ε`:"),
        (2, 2, ["Submodule.span ℂ (Prod.fst '' 𝓘), Quot x P Ψ 1", "Submodule.span ℂ (Prod.snd '' 𝓘), Quot x Pd Ψ 1"],
         "some combination of the integrals times `P` is 1, and the same for the duals and `Pd`: `P` and `Pd` "
         "are exactly the common denominators;"),
        (3, 3, ["Quot x P Ψ.1 e ∧ Quot x Pd Ψ.2 e'", "e' (1 - s) = ε s * e s"],
         "and for every pair, the integral times `P` and the dual times `Pd` are functions `e`, `e'` of the "
         "kind `Quot` allows, with e'(1 − s) = ε(s)·e(s): the local functional equation."),
    ],
    LC + "Quot": [
        (1, 3, ["e s * ((x.q : ℂ) ^ s) ^ N = p.eval ((x.q : ℂ) ^ s)", "c < s.re → e s = Ψ s * P s"],
         "`e` is a polynomial in q^s divided by a power of q^s, and equals Ψ·P wherever the real part of `s` "
         "is large enough: Ψ·P continues to a Laurent polynomial in q^s."),
    ],
    LC + "WD.eps": [
        (1, 2, ["ε x ψ (V.tr * nrm s)", "detOn (-(x.q : ℂ) ^ (-s) • V.ρ Φ) V.inv",
                "V.inertiaInvariantsKerMonodromy"],
         "The ε-factor of a Weil–Deligne representation `V` at `s`: the ε-factor of the trace of `V` twisted "
         "by the `s`-th power of the norm, times the determinant of −q^(−s)·ρ(Φ) on the inertia invariants "
         "divided by the same on the part of them killed by `N`."),
    ],
    LC + "WD.inv": [
        (1, 1, ["⨅ _ : deg w = 0, LinearMap.ker (V.ρ w - 1).mulVecLin"],
         "The inertia invariants of `V`: the vectors fixed by every element of degree 0."),
    ],
    LC + "LF.nrm": [
        (1, 1, ["(x.q : ℂ) ^ (deg w * s)"],
         "The `s`-th power of the norm on the Weil group: q to the power degree times `s`."),
    ],
    LC + "Irr.SC": [
        (1, 2, ["∀ i, 0 < i → i < n", "c = σ.π (RamanujanSelberg.uni u) a - a} = ⊤"],
         "σ is supercuspidal: for every `i` strictly between 0 and `n`, the vectors σ(u)a − a with `u` in "
         "the unipotent radical of the block upper triangular group of sizes `i` and n − i span the whole "
         "space. Every such Jacquet module is zero."),
    ],
    RS + "uni": [
        (1, 2, ["⟨1 + blk x, 1 - blk x"],
         "The unipotent matrix 1 + x, for `x` in the upper right block; its inverse is 1 − x, with the "
         "proofs."),
    ],
    RS + "blk": [
        (1, 2, ["if h : a.val < i ∧ i ≤ b.val then x ⟨(a, b), h⟩ else 0"],
         "The matrix that is `x` in the upper right block, rows below `i` and columns from `i`, and 0 "
         "elsewhere."),
    ],
    RS + "Blk": [
        (1, 1, ["{p : Fin n × Fin n // p.1.val < i ∧ i ≤ p.2.val}"],
         "The positions of the upper right block: the row below `i`, the column from `i` on."),
    ],
    LC + "WD.WeilDeligneLFactorInv": [
        (1, 1, ["detOn (1 - (x.q : ℂ) ^ (-s) • V.ρ Φ) V.inertiaInvariantsKerMonodromy"],
         "The inverse of the L-factor of `V`: the determinant of 1 − q^(−s)·ρ(Φ) on the inertia invariants "
         "killed by `N`, Φ being used as a Frobenius element."),
    ],
    LC + "WD.inertiaInvariantsKerMonodromy": [
        (1, 1, ["V.inv ⊓ LinearMap.ker V.N.mulVecLin"],
         "The inertia invariants of `V` that `N` kills."),
    ],
    LC + "detOn": [
        (1, 2, ["if h : ∀ a ∈ S, A.mulVecLin a ∈ S then LinearMap.det (A.mulVecLin.restrict h) else 0"],
         "The determinant of a matrix on a subspace it carries into itself, and 0 if it does not."),
    ],
    LC + "Irr.IsCentralCharacter": [
        (1, 1, ["σ.π (RamanujanSelberg.blockScalarDiagonal n z) a = (ω z : ℂ) • a"],
         "ω is the central character of σ: the scalar matrix `z` acts as multiplication by ω(z)."),
    ],
    LC + "WD.IsTensorProductWD": [
        (1, 3, ["l = n * m", "Submodule.span ℂ {c | ∃ a b, c = t a b} = ⊤",
                "U.N *ᵥ t a b = t (V.N *ᵥ a) b + t a (V'.N *ᵥ b)", "U.ρ w *ᵥ t a b = t (V.ρ w *ᵥ a) (V'.ρ w *ᵥ b)"],
         "`U` is the tensor product of `V` and `V'`: its dimension is the product, and there is a bilinear "
         "map onto a spanning set for which ρ acts on both factors at once and `N` by the Leibniz rule."),
    ],
    LC + "WD.IsDual": [
        (1, 2, ["V.Nᵀ * B.val = -(B.val * U.N)", "(V.ρ w)ᵀ * B.val * U.ρ w = B.val"],
         "`U` is the dual of `V`: an invertible matrix `B` pairs them so that ρ is preserved and `N` is "
         "skew."),
    ],
    LC + "WD.Irr": [
        (1, 1, ["0 < n", "V.ρ w *ᵥ a ∈ S) → S = ⊥ ∨ S = ⊤"],
         "`V` is irreducible: of positive dimension, with no subspace stable under ρ but zero and the "
         "whole. `N` is not mentioned."),
    ],
    LC + "Natural": [
        (1, 2, ["∀ x y (e : Ext x y)", "(a x w : x.K) = e.nm (a y w')", "e.deg = 1 →"],
         "For every extension `e` of local fields from `x` to `y`: the Artin map of `x` at the restriction "
         "of an element is the norm of the Artin map of `y` at that element. And when `e` has degree 1, so "
         "that the two are the same local field presented twice,"),
        (3, 4, ["(∀ b, D.ψ b = D'.ψ (e.f b)) → WD.IsRes e V U", "ε x D.ψ V.tr = ε y D'.ψ U.tr"],
         "the ε-factors agree for matching characters and matching Weil–Deligne representations,"),
        (5, 6, ["j (σ.π g b) = τ.π (GeneralLinearGroup.map e.f g) (j b)", "WD.IsRes e (r x n σ) (r y n τ)"],
         "and matching representations of the two groups are sent by `r` to matching Weil–Deligne "
         "representations."),
    ],
    LC + "WD.IsRes": [
        (1, 2, ["U.N * X.val = X.val * V.N", "e.Im w' w → U.ρ w' * X.val = X.val * V.ρ w"],
         "`U`, over the larger field, is the restriction of `V`: up to a change of basis they have the same "
         "`N`, and ρ of `U` at an element is ρ of `V` at its restriction."),
    ],
    LC + "Ext.deg": [
        (1, 1, ["Module.finrank x.K y.K"],
         "The degree of the extension: the dimension of the larger field over the smaller."),
    ],
    LC + "Ext.nm": [
        (1, 1, ["Algebra.norm x.K a"],
         "The norm from the larger field to the smaller."),
    ],
    LC + "LF.G": [
        (1, 1, ["GL (Fin n) x.K"],
         "The group GL_n of the local field."),
    ],
    LC + "LocalDataNonempty": [
        (1, 2, ["Nonempty (Ms x)", "Continuous ψ → ψ ≠ 1 → ∃ D : Ms x, D.ψ = ψ", "∃ Φ : x.W, deg Φ = -1",
                "∃! w, e.Im w' w"],
         "Every local field has a measurement datum, one for each nontrivial continuous additive character, "
         "and an element of its Weil group of degree −1; and along an extension every element of the upper "
         "Weil group has exactly one restriction."),
        (3, 4, ["(w : RamanujanSelberg.Pl K)", "∃ e : Ext (lf (w.under (𝓞 F))) (lf w), e.Over"],
         "For an extension of number fields and a finite place `w` of the upper one, the local field at `w` "
         "is an extension of the local field at the place below, over the extension of number fields."),
    ],
    LC + "Ext.Im": [
        (1, 1, ["∀ z, e.b (w.1.1 z) = w'.1.1 (e.b z)"],
         "`w` is the restriction of `w'`: they act alike on the algebraic closures once these are "
         "identified by `e`."),
    ],
    LC + "Ext.Over": [
        (1, 2, ["e.f (algebraMap F _ a) = algebraMap K (lf w).K (algebraMap F K a)"],
         "The extension of local fields is over the extension of number fields: on the smaller number field "
         "the two ways into the upper local field agree."),
    ],
    LC + "LF.deg": [
        (1, 1, ["w.1.2.toAdd"],
         "The degree of an element of the Weil group: its integer component."),
    ],
    LC + "WD.Iso": [
        (1, 1, ["U.N * X.val = X.val * V.N ∧ ∀ w, U.ρ w * X.val = X.val * V.ρ w"],
         "Two Weil–Deligne representations are isomorphic: an invertible matrix carries ρ and `N` of the one "
         "to those of the other."),
    ],
    LC + "WD.tr": [
        (1, 1, ["(V.ρ w).trace"],
         "The trace of `V`: the function on the Weil group w ↦ trace of ρ(w)."),
    ],
    LC + "Mat": [
        (1, 1, ["Matrix (Fin n) (Fin n) ℂ"],
         "The `n` by `n` complex matrices."),
    ],
    LC + "All": [
        (1, 1, ["∃ (x : LF) (c : x.K ≃+* ℚ_[p]), Continuous c"],
         "Every field of p-adic numbers is, as a topological ring, the field of some `LF`;"),
        (2, 3, ["(L : IntermediateField x.K x.Kb)", "FiniteDimensional x.K L", "z ∈ L ↔ ∃ a : y.K, e.b z = algebraMap _ _ a"],
         "and every finite extension of the field of an `LF` inside its algebraic closure is the field of "
         "another `LF`, by an extension `e`. The local fields given as completions of number fields are "
         "closed under finite extension."),
    ],
    LC + "Ext": [
        (1, 5, ["f : x.K →+* y.K", "Continuous f", "b : x.Kb ≃+* y.Kb", "b (algebraMap _ _ a) = algebraMap _ _ (f a)"],
         "An extension of local fields from `x` to `y`: a continuous homomorphism of the fields and an "
         "isomorphism of their algebraic closures that agree on the smaller field."),
    ],
    LC + "Ms": [
        (1, 4, ["structure Ms (x : LF)", "ψ : AddChar x.K Circle", "ne : ψ ≠ 1"],
         "A measurement datum for a local field: a continuous nontrivial additive character ψ;"),
        (5, 7, ["dx : Measure x.K", "[haar : dx.IsAddHaarMeasure]", "dx {a | ‖a‖ ≤ 1} * dx {b | ∀ a, ‖a‖ ≤ 1 → ψ (a * b) = 1} = 1"],
         "a Haar measure on the field that is self-dual for ψ: the measure of the integers times the measure "
         "of their dual lattice is 1;"),
        (8, 9, ["ϖ : x.Kˣ", "RamanujanSelberg.Unif x.v ϖ"],
         "a uniformiser ϖ;"),
        (10, 11, ["dk : ∀ m, Measure (RamanujanSelberg.KO x.v m)", "(dk m).IsHaarMeasure"],
         "and a Haar measure on the integral matrices of each size. The text does not fix its total mass."),
    ],
    AR + "WellDefined": [
        (1, 1, ["(π : Rep F n), π.Cuspidal", "∃ x, π.HasCentralExponent₃ x"],
         "For every number field and every cuspidal representation π of GL_n of its adeles: π has a central "
         "exponent;"),
        (2, 3, ["∃ φ, π.Rec rec φ", "(φ.fin v).Iso (φ'.fin v)", "Nonempty ((φ.inf τ).Equiv (φ'.inf τ))"],
         "π has a family φ of Langlands parameters; and two such families are isomorphic at every finite "
         "place and equivalent at every complex embedding."),
    ],
    AR + "Rep.Rec": [
        (1, 1, ["π.RecFin rec φ ∧ ∀ τ, π.RecAt τ (φ.inf τ)"],
         "φ is a family of parameters of π: at the finite places and at every complex embedding τ."),
    ],
    AR + "Rep.RecFin": [
        (1, 2, ["∃ σ : LocalCorrespondence.Irr (lf v) n, π.Loc v σ.π ∧ (rec _ _ σ).Iso (φ.fin v)"],
         "At every finite place `v`, π has a local component σ whose image under the local correspondence is "
         "isomorphic to the parameter at `v`."),
    ],
    AR + "Rep.Loc": [
        (1, 2, ["(σ : Representation ℂ (GL (Fin n) (v.adicCompletion F)) Y)",
                "T (σ g y) - rt (finitePlaceEmbedding v g) (T y) ∈ π.W"],
         "σ is a local component of π at `v`: there is a linear map from the space of σ into the functions "
         "of π, not all into the smaller space, that carries the action of σ to right translation by the "
         "group at `v`, up to the smaller space."),
    ],
    RS + "finitePlaceEmbedding": [
        (1, 2, ["GL (Fin n) (v.adicCompletion F) →* G F n", "RestrictedProduct.single"],
         "GL_n of the completion at a finite place `v`, inside GL_n of the adeles: a matrix goes to the "
         "adelic matrix that is itself at `v` and the identity elsewhere."),
        (3, 6, ["map_zero'", "map_mul'"],
         "The proofs that the underlying map of rings respects 0, sums and products. Not read."),
    ],
    AR + "Rep.RecAt": [
        (1, 1, ["(τ : F →+* ℂ)", "Representation ℂ (ArchimedeanLanglandsParameter.W τ) (Fin n → ℂ)"],
         "`a`, a representation of the Weil group at the complex embedding τ, is the parameter of π there:"),
        (2, 2, ["(InfinitePlace.mk τ).Completion ≃+* ℝ", "ArchimedeanLanglandsParameter.IsRealParameterOf"],
         "for every identification of the completion at τ with the real numbers, `a` is the real parameter "
         "of what π receives from GL_n of the real numbers;"),
        (3, 4, ["(InfinitePlace.mk τ).Completion ≃+* ℂ", "ArchimedeanLanglandsParameter.IsComplexParameterOf"],
         "and for every continuous identification with the complex numbers that agrees with τ, `a` is the "
         "complex parameter. Only one of the two kinds of identification exists at a given place."),
    ],
    AR + "Rep.Receives": [
        (1, 3, ["(j : GL (Fin n) 𝕜 →* G F n) (M : Set (GL (Fin n) 𝕜 → ℂ))", "∃ f ∈ M, T f ∉ π.W",
                "T (rt k f) - rt (j k) (T f) ∈ π.W", "T (lie (.id _) X f) - lie j X (T f) ∈ π.W"],
         "π receives the set `M` of functions on GL_n of the real or complex numbers through `j`: a linear "
         "map carries `M` into the functions of π, not all into the smaller space, and carries right "
         "translation by unitary matrices and differentiation along the Lie algebra to the same on the "
         "adelic group, up to the smaller space."),
    ],
    AP + "IsRealParameterOf": [
        (1, 2, ["(R : Set (GL (Fin n) ℝ → ℂ) → Prop)", "x.1.val = ⟨0, 0, 1, 0⟩", "IsOrderedWeightBasis ρ b l u"],
         "ρ is the real parameter of whatever `R` holds of: there are an ordered weight basis `b` with "
         "integers `l` and complex numbers `u`, exponents `e`, and an element `x` of the group that is the "
         "quaternion j, such that"),
        (3, 5, ["l a = 0 → ρ x (b a) = (-1 : ℂ) ^ e a • b a", "ρ x (b a) = b a' ∧ Odd (e a + e a' + l a)",
                "l a < 0 → ∃ a', a.val = a'.val + 1 ∧ 0 < l a'"],
         "j acts on a basis vector of weight 0 by the sign (−1)^e; a vector of positive weight is sent by j "
         "to the next one, with a parity condition; and a vector of negative weight comes just after one of "
         "positive weight. The basis is made of characters and of two-dimensional blocks;"),
        (6, 6, ["principalSeries (fun a => realQuasiCharacter (e a) (u a + l a / 2))",
                "DiscreteSeriesBlockCondition a a' (l a) f"],
         "and `R` holds of the functions in the principal series of the characters sign^e·|x|^(u + l/2) "
         "that satisfy the discrete series condition on each two-dimensional block."),
    ],
    AP + "IsOrderedWeightBasis": [
        (1, 2, ["x.1.val = z → ρ x (b a) = complexQuasiCharacter (l a) (u a) z • b a", "Antitone fun a => (u a).re"],
         "`b` is an ordered weight basis: a complex number `z` in the group acts on the `a`-th basis vector by "
         "the character of `z` with integer l_a and exponent u_a, and the real parts of the u_a decrease."),
    ],
    AP + "principalSeries": [
        (1, 2, ["(χ : Fin n → 𝕜 → ℂ)", "SmoothAt (.id _) f", "k.val ∈ unitaryGroup _ 𝕜"],
         "The principal series of the characters χ: the functions on GL_n of the real or complex numbers "
         "that are smooth, whose right translates by unitary matrices span a finite-dimensional space,"),
        (3, 4, ["b.val.BlockTriangular id → f (b * g) =", "(((n : ℂ) - 1) / 2 - a.val)"],
         "and that under left multiplication by an upper triangular `b` are multiplied by the product of the "
         "χ_a of the diagonal entries, with the half-sum shift |b_aa|^((n−1)/2 − a), doubled for the complex "
         "numbers. Normalised induction from the Borel subgroup."),
    ],
    RS + "SmoothAt": [
        (1, 2, ["ContDiffOn ℝ ∞ Φ {x | (Matrix.of x).det ≠ 0}", "φ (g * j h) = Φ h.val"],
         "A function on a group `H` is smooth along `j`: for each `g`, h ↦ φ(g·j(h)) is an infinitely "
         "differentiable function of the entries of the matrix `h`."),
    ],
    AP + "DiscreteSeriesBlockCondition": [
        (1, 3, ["Real.cos θ - 1", "Real.sin θ • (single a a' 1 - single a' a 1)", "|m| ≤ k",
                "f (r θ * g) * exp (-(m * θ * I)) = 0"],
         "For the rotations by θ in the plane of the coordinates `a` and `a'`: the Fourier coefficients of "
         "θ ↦ f(r(θ)g) of every order `m` with |m| at most `k` vanish. Only the rotation types above `k` "
         "occur, as in a discrete series."),
    ],
    AP + "realQuasiCharacter": [
        (1, 1, ["((SignType.sign x : ℝ) : ℂ) ^ e * (|x| : ℝ) ^ u"],
         "The character of the real numbers x ↦ sign(x)^e·|x|^u."),
    ],
    RS + "infinitePlaceEmbedding": [
        (1, 2, ["(w : InfinitePlace F) (e : w.Completion ≃+* 𝕜)", "GL (Fin n) 𝕜 →* G F n", "Pi.single"],
         "GL_n of the real or complex numbers, identified by `e` with the completion at an infinite place "
         "`w`, inside GL_n of the adeles: a matrix goes to the adelic matrix that is itself at `w` and the "
         "identity elsewhere."),
        (3, 5, ["map_zero'", "map_mul'"],
         "The proofs that the underlying map of rings respects 0, sums and products. Not read."),
    ],
    AP + "IsComplexParameterOf": [
        (1, 2, ["(R : Set (GL (Fin n) ℂ → ℂ) → Prop)", "IsOrderedWeightBasis ρ b l u",
                "R (principalSeries fun a => complexQuasiCharacter (l a) (u a))"],
         "ρ is the complex parameter of whatever `R` holds of: ρ has an ordered weight basis, and `R` holds "
         "of the principal series of its characters."),
    ],
    AP + "complexQuasiCharacter": [
        (1, 1, ["(z / ‖z‖) ^ l * (‖z‖ : ℂ) ^ (2 * u)"],
         "The character of the nonzero complex numbers z ↦ (z/|z|)^l·|z|^(2u)."),
    ],
    AR + "Rep.Cuspidal": [
        (1, 1, ["0 < n ∧ π.W = ⊥ ∧ ∀ φ ∈ π.V, HasVanishingConstantTerms φ"],
         "π is cuspidal: `n` is positive, the smaller space is zero, and every function of π has vanishing "
         "constant terms."),
    ],
    AR + "HasVanishingConstantTerms": [
        (1, 2, ["∀ i, 0 < i → i < n", "[μ.IsAddHaarMeasure]"],
         "For every `i` strictly between 0 and `n`, every Haar measure on the upper right block over the "
         "adeles and every set `E`"),
        (3, 4, ["IsAddFundamentalDomain", "AdeleRing.principalSubgroup (𝓞 F) F", "∫ x in E, φ (uni x * g) ∂μ = 0"],
         "that is a fundamental domain for the block over the number field: the integral of φ(u·g) over the "
         "unipotent matrices `u` of `E` is 0, for every `g`. The constant term along every maximal parabolic "
         "subgroup vanishes."),
    ],
    RS + "instMeasurableSpaceForallBlkAd": [
        (1, 1, ["MeasurableSpace (Blk n i → Ad F) := borel _"],
         "The upper right block over the adeles is measured by its Borel sets."),
    ],
    AR + "AdelicFunction": [
        (1, 1, ["G F n → ℂ"],
         "A complex function on GL_n of the adeles."),
    ],
    RS + "G": [
        (1, 1, ["GL (Fin n) (Ad F)"],
         "GL_n of the adeles of `F`."),
    ],
    AR + "Rep.HasCentralExponent₃": [
        (1, 1, ["‖c‖ = adelicAbs z.val ^ (n * x)", "rt (blockScalarDiagonal n z) φ - c • φ ∈ π.W"],
         "π has central exponent `x`: every scalar matrix `z` acts on π by a number of absolute value |z| to "
         "the power n·x, up to the smaller space."),
    ],
    AR + "adelicAbs": [
        (1, 1, ["∏ w : InfinitePlace F, ‖x.1 w‖ ^ w.mult", "∏ᶠ v : Pl F, ‖x.2 v‖"],
         "The absolute value of an adele: the product of its absolute values at the infinite places, squared "
         "at the complex ones, and at the finite places."),
    ],
    LC + "lf": [
        (1, 1, ["(v : RamanujanSelberg.Pl F) : LF := ⟨F, v⟩"],
         "The local field of a number field at a finite place."),
    ],
    AP + "W": [
        (1, 2, ["Subgroup ℍˣ", "Subgroup.normalizer {x : ℍˣ | ∃ z : ℂ, x.val = z}",
                "Subgroup.centralizer {x : ℍˣ | ∃ y, x.val = τ y}"],
         "The Weil group at a complex embedding τ, inside the nonzero quaternions: the normaliser of the "
         "complex numbers, meeting the centraliser of the image of τ. For a real embedding that is the "
         "complex numbers and j times them; for a complex one, the complex numbers alone."),
    ],
    RS + "Pl": [
        (1, 1, ["HeightOneSpectrum (𝓞 F)"],
         "The finite places of `F`: the nonzero prime ideals of its ring of integers."),
    ],
    "ArtinGalois.Head.ArtinAll": [
        (1, 2, ["[NumberField F] [Field L] [Algebra F L] [IsGalois F L]", "(ρ : Gal(L/F) →* GL (Fin N) ℂ)",
                "Continuous ρ → (ArtinSatoTate.rep ρ).IsIrreducible → ρ ≠ 1"],
         "For every number field `F`, every Galois extension `L` of it, finite or not, and every continuous "
         "irreducible complex representation ρ of the Galois group that is not trivial,"),
        (3, 3, ["Differentiable ℂ Λ ∧ ArtinSatoTate.IsArtinLFunction ρ Λ"],
         "there is an entire function that is the Artin L-function of ρ."),
    ],
    "ArtinSatoTate.IsArtinLFunction": [
        (1, 3, ["(Φ : ∀ v : HeightOneSpectrum (𝓞 F), FrobAt L v)", "1 < s.re", "HasProd",
                "(Ideal.absNorm v.asIdeal : ℂ) ^ (-s)"],
         "Λ is the Artin L-function of ρ: for every choice of Frobenius data at the finite places and every "
         "`s` of real part above 1, the product over the places of the inverses of the Euler factors at "
         "Nv^(−s) converges to Λ(s)."),
    ],
    "ArtinSatoTate.FrobAt.euler": [
        (1, 5, ["LinearMap.det (1 - x • Representation.toInvariants", "Φ.P.inertia", "Φ.σ"],
         "The Euler factor at a place: the determinant of 1 − x·Frobenius on the vectors of ρ fixed by the "
         "inertia group of the chosen prime."),
    ],
    "ArtinSatoTate.FrobAt": [
        (1, 4, ["P : Ideal (𝓞 L)", "P.IsPrime", "P.LiesOver v.asIdeal"],
         "Frobenius data at a finite place `v`: a prime ideal `P` of the upper field over `v`,"),
        (5, 6, ["σ : MulAction.stabilizer Gal(L/F) P", "x ^ Ideal.absNorm v.asIdeal ∈ P"],
         "and an element σ of its decomposition group that acts on the integers modulo `P` as the power "
         "x ↦ x^(Nv): a Frobenius element."),
    ],
    "ArtinSatoTate.rep": [
        (1, 2, ["Representation ℂ Gal(L/F) (Fin N → ℂ)", "Matrix.toLinAlgEquiv'"],
         "A homomorphism to invertible matrices, as a representation on the space of column vectors."),
    ],
    "ArtinGalois.Head.DedekindAll": [
        (1, 2, ["[Algebra F K]", "Differentiable ℂ g", "dedekindZeta K s = g s * dedekindZeta F s"],
         "For every extension `K` of a number field `F` there is an entire function `g` with ζ_K = g·ζ_F "
         "where the real part of `s` is above 1."),
    ],
    "ArtinAllFields.EF.Head": [
        (1, 1, ["LocalCorrespondence.IsLocalLanglandsData a ε rec", "[NumberField F]"],
         "For every local Langlands datum and every number field `F`:"),
        (2, 2, ["AutomorphicRepresentation.StrongArtin F rec (fun _ _ => True)", "[Algebra F K]"],
         "the strong Artin statement holds for `F`, and for every extension `K` of `F`,"),
        (3, 3, ["AutomorphicRepresentation.Induction F rec", "AutomorphicRepresentation.BaseChange F rec"],
         "automorphic induction and base change exist. This is the last part of `Main` without the "
         "condition that the fields be Galois over ℚ."),
    ],
    AR + "Automorphic": [
        (1, 2, ["(M : Match) : Notion", "(σ : ∀ i, Rep F (m i)) (x : Fin r → ℝ)", "ψ.IsIsobaricSum rec σ x",
                "(∀ i, x i ∈ u) ∧ Antitone x ∧ P.Quotient σ ∧ M rec P (h ▸ ψ)"],
         "A family ψ of parameters is automorphic with exponents in the set `u`: there are cuspidal "
         "representations σ_i of sizes adding to `n`, with decreasing central exponents x_i in `u`, of which "
         "ψ is the isobaric sum; and a representation `P` of GL_n that is a quotient of the representation "
         "induced from the σ_i and that the relation `M` matches with ψ."),
    ],
    AR + "Fam.IsIsobaricSum": [
        (1, 1, ["ψ.Sum rec σ ∧ ∀ i, (σ i).HasCentralExponent₃ (x i)"],
         "ψ is the sum of the σ_i, and each σ_i has central exponent x_i."),
    ],
    AR + "Fam.Sum": [
        (1, 3, ["(σ i).Cuspidal ∧ (σ i).Rec rec (φ i)", "LocalCorrespondence.WD.IsSum (fun i => (φ i).fin v) 0 (ψ.fin v)",
                "Representation.directSum fun i => (φ i).inf τ"],
         "ψ is the sum of the σ_i: each σ_i is cuspidal with parameters φ_i, and ψ is the direct sum of the "
         "φ_i at every finite place and at every complex embedding."),
    ],
    LC + "WD.IsSum": [
        (1, 3, ["n = ∑ i, d i", "⨆ i, LinearMap.range (j i).mulVecLin = ⊤",
                "U.ρ w * j i = nrm (s i) w • (j i * (V i).ρ w)"],
         "`U` is the direct sum of the V_i, the `i`-th twisted by the s_i-th power of the norm: the "
         "dimensions add, and maps j_i with images spanning everything carry `N` and the twisted ρ of each "
         "V_i to those of `U`."),
    ],
    AR + "Rep.Quotient": [
        (1, 2, ["∃ V₀ V₁, IrrSub V₀ V₁ ∧ (∀ f, f ∈ V₁ ↔ InInd σ f) ∧ P.IsoTo V₀ V₁"],
         "`P` is a quotient of the representation induced from the σ_i: the induced space has a subspace "
         "with irreducible quotient, and `P` is isomorphic to that quotient."),
    ],
    AR + "Rep.IsoTo": [
        (1, 1, ["V₁.map T ⊔ π.W = π.V"],
         "π is isomorphic to the quotient of `V₁` by `V₀`: a linear map `T` carries `V₁` onto the functions "
         "of π up to the smaller space,"),
        (2, 3, ["T f ∈ π.W ↔ f ∈ V₀", "T (lie j X f) - lie j X (T f) ∈ π.W",
                "T (rt (finiteAdelicInclusion h) f) - rt (finiteAdelicInclusion h) (T f) ∈ π.W"],
         "sends into the smaller space exactly `V₀`, and up to the smaller space commutes with "
         "differentiation along the Lie algebras at the infinite places, with the unitary matrices there, and "
         "with the group over the finite adeles."),
    ],
    AR + "AtInf": [
        (1, 2, ["∀ w : InfinitePlace F", "P ℝ (infinitePlaceEmbedding w e)", "P ℂ (infinitePlaceEmbedding w e)"],
         "A property holds at infinity: at every infinite place, for every identification of the completion "
         "with the real numbers, and every continuous one with the complex numbers."),
    ],
    AR + "jArch": [
        (1, 2, ["GL (Fin n) (InfiniteAdeleSpace F) →* G F n", "InfiniteAdeleRing.ringEquiv_mixedSpace"],
         "GL_n of the product of the completions at the infinite places, inside GL_n of the adeles, the "
         "identity at the finite places."),
    ],
    AR + "finiteAdelicInclusion": [
        (1, 1, ["GL (Fin n) (FiniteAdeleRingOf F) →* G F n"],
         "GL_n of the finite adeles, inside GL_n of the adeles, the identity at the infinite places."),
    ],
    RS + "emb": [
        (1, 2, ["(ι : A →ₙ+* B)", "(1 + (g - 1).map ι : Matrix (Fin n) (Fin n) B)"],
         "A map of rings ι that need not send 1 to 1 gives a homomorphism of the groups GL_n: `g` goes to "
         "1 + ι(g − 1)."),
        (3, 6, ["map_one'", "noncomm_ring"],
         "The proofs that this respects 1 and products. Not read."),
    ],
    RS + "lie": [
        (1, 2, ["deriv (fun t : ℝ => φ (g * j (Matrix.isUnit_exp ((t : 𝕜) • X)).unit)) 0"],
         "The derivative of φ along the matrix `X`: of t ↦ φ(g·j(exp(tX))) at 0."),
    ],
    AR + "FiniteAdeleRingOf": [
        (1, 1, ["FiniteAdeleRing (𝓞 F) F"],
         "The finite adeles of `F`."),
    ],
    AR + "InfiniteAdeleSpace": [
        (1, 1, ["mixedEmbedding.mixedSpace F"],
         "The product of the real and complex completions of `F`, in the library's form."),
    ],
    AR + "UnitaryMatrices": [
        (1, 1, ["{k | k.val ∈ unitaryGroup (Fin n) A}"],
         "The invertible matrices that are unitary."),
    ],
    AR + "InInd": [
        (1, 3, ["SmFin f ∧ ∀ k ∈ AdelicMaximalCompact", "∃ Φ ∈ prods fun i => ((σ i).V", "HasLeviBlocks p y →",
                "f (p * k) = (∏ i, adelicAbs (y i).val.det ^ rho m i : ℝ) * Φ y"],
         "`f` lies in the representation induced from the σ_i: it is smooth and finite under the maximal "
         "compact subgroup, and for every `k` in that subgroup, p ↦ f(p·k) on the block upper triangular "
         "matrices is a combination of products of functions of the σ_i in the diagonal blocks, times the "
         "half-sum shift ∏ |det y_i|^(ρ_i)."),
    ],
    AR + "AdelicMaximalCompact": [
        (1, 2, ["g = jArch k * finiteAdelicInclusion h", "h.val a b v ∈ v.adicCompletionIntegers F"],
         "The maximal compact subgroup: a unitary matrix at the infinite places times a matrix over the "
         "finite adeles that is integral with integral inverse at every place."),
    ],
    AR + "SmFin": [
        (1, 2, ["IsOpen {k | rt (finiteAdelicInclusion k) φ = φ}"],
         "φ is smooth and finite: it is fixed on the right by an open subgroup of the finite adelic group;"),
        (3, 4, ["ContDiffOn ℝ ∞ Φ {x | IsUnit (Matrix.of x).det}", "φ (g * jArch h) = Φ h.val"],
         "it is infinitely differentiable in the variable at the infinite places;"),
        (5, 5, ["FiniteDimensional ℂ (Submodule.span ℂ", "ψ = rt (jArch k) φ"],
         "and its right translates by unitary matrices at the infinite places span a finite-dimensional "
         "space."),
    ],
    AR + "rho": [
        (1, 1, ["((∑ j with i < j, m j : ℕ) - (∑ j with j < i, m j : ℕ) : ℝ) / 2"],
         "The half-sum shift of the `i`-th block: half of the sizes of the later blocks minus the earlier "
         "ones."),
    ],
    AR + "HasLeviBlocks": [
        (1, 3, ["p.val.BlockTriangular", "= (y i).val a b"],
         "`p` is block upper triangular for blocks of sizes m_i, with diagonal blocks the y_i."),
    ],
    AR + "prods": [
        (1, 2, ["Φ = fun y => ∏ i, φ i (y i)"],
         "The span of the products of functions, one from each given set, of separate variables."),
    ],
    AR + "IrrSub": [
        (1, 2, ["Stable W ∧ Stable V ∧ W < V", "U = W ∨ U = V"],
         "`W` inside `V`, both stable, `W` strictly smaller, with no stable space strictly between: the "
         "quotient is irreducible."),
    ],
    AR + "Stable": [
        (1, 2, ["lie j X φ ∈ U", "rt (jArch k) φ ∈ U", "rt (finiteAdelicInclusion h) φ ∈ U"],
         "A space of functions is stable: under differentiation along the Lie algebras at the infinite "
         "places, under right translation by the unitary matrices there, and under right translation by the "
         "group over the finite adeles."),
    ],
    AR + "Match": [
        (1, 1, ["LocalCorrespondence.Rec →", "Rep F n → Fam F n → Prop"],
         "A relation, depending on a local correspondence, between representations and families of "
         "parameters."),
    ],
    AR + "Notion": [
        (1, 1, ["Fam F n → Set ℝ → Prop"],
         "A notion of being automorphic: a property of a family of parameters and a set of real numbers."),
    ],
    AR + "Fam": [
        (1, 3, ["fin : ∀ v : Pl F, LocalCorrespondence.WD (lf v) n",
                "inf : ∀ τ : F →+* ℂ, Representation ℂ (ArchimedeanLanglandsParameter.W τ) (Fin n → ℂ)"],
         "A family of parameters of dimension `n` for a number field: a Weil–Deligne representation at each "
         "finite place, and a representation of the Weil group at each complex embedding."),
    ],
    AR + "Rep": [
        (1, 3, ["structure Rep", "V : Submodule ℂ (AdelicFunction F n)", "W : Submodule ℂ (AdelicFunction F n)"],
         "An automorphic representation of GL_n over `F`: two spaces `V` and `W` of functions on the adelic "
         "group,"),
        (4, 5, ["∀ φ ∈ V, IsAut φ", "irr : IrrSub W V"],
         "the functions of `V` automorphic, and `W` inside `V` with irreducible quotient. The representation "
         "is the quotient."),
    ],
    AR + "Induction": [
        (1, 2, ["(π : Rep K n) x, π.Cuspidal → π.HasCentralExponent₃ x",
                "(ψ : Fam F (n * Module.finrank F K)), π.Rec rec φ ∧ φ.Ind ψ ∧ A ψ {x}"],
         "Automorphic induction from `K` to `F`: every cuspidal π of GL_n over `K` with central exponent `x` "
         "has parameters φ whose induction ψ to `F`, of dimension `n` times the degree, is automorphic in "
         "the sense `A` with exponent `x`."),
    ],
    AR + "Fam.Ind": [
        (1, 1, ["(φ : Fam K n) (ψ : Fam F l)"],
         "ψ, over `F`, is the induction of φ, over `K`:"),
        (2, 3, ["{w : Pl K // w.under (𝓞 F) = v}", "LocalCorrespondence.WD.IsInd e (fun w => φ.fin w.1) (ψ.fin v)"],
         "at every finite place `v` of `F`, the parameter of ψ is induced from those of φ at the places above "
         "`v`;"),
        (4, 6, ["{w : InfinitePlace K // w.comap (algebraMap F K) = .mk τ}", "Representation.coind"],
         "and at every complex embedding τ of `F`, it is the direct sum of the representations coinduced "
         "from those of φ at the infinite places above."),
    ],
    LC + "WD.IsInd": [
        (1, 4, ["n = ∑ i, (e i).deg * m", "⨆ i, ⨆ w, LinearMap.range (U.ρ w * j i).mulVecLin = ⊤",
                "(e i).Im w' w → U.ρ w * j i = j i * (V i).ρ w'"],
         "`U` is the sum of the inductions of the V_i along the extensions e_i: its dimension is the sum of "
         "degree times dimension, and maps j_i from the V_i, compatible with `N` and with ρ on the smaller "
         "Weil groups, have translates that span `U`."),
    ],
    AR + "BaseChange": [
        (1, 2, ["(π : Rep F n) x, π.Cuspidal → π.HasCentralExponent₃ x",
                "(ψ : Fam K n), π.Rec rec φ ∧ φ.Res ψ ∧ A ψ {x}"],
         "Base change from `F` to `K`: every cuspidal π of GL_n over `F` with central exponent `x` has "
         "parameters φ whose restriction ψ to `K` is automorphic in the sense `A` with exponent `x`."),
    ],
    AR + "Fam.Res": [
        (1, 3, ["LocalCorrespondence.WD.IsRes e (φ.fin v) (ψ.fin w)",
                "(φ.inf (τ.comp (algebraMap F K))).comp"],
         "ψ, over `K`, is the restriction of φ, over `F`: at every finite place of `K` over one of `F` the "
         "parameter is restricted, and at every complex embedding of `K` it is the parameter of φ at the "
         "embedding of `F` below, restricted to the smaller Weil group."),
    ],
    AR + "StrongArtin": [
        (1, 1, ["(H : ∀ N, (Gal(AlgebraicClosure F/F) →* GL (Fin N) ℂ) → Prop)"],
         "The strong Artin statement for `F`, for the Galois representations a condition `H` allows:"),
        (2, 3, ["Continuous ρ → 0 < N", "(ρ σ).val *ᵥ y ∈ W) → W = ⊥ ∨ W = ⊤", "H N ρ"],
         "for every continuous complex representation ρ of the absolute Galois group, of positive dimension "
         "`N`, irreducible, and allowed by `H`,"),
        (4, 4, ["∃ (π : Rep F N) (φ : Fam F N), π.Cuspidal ∧ π.Unitary ∧ π.Rec rec φ ∧ φ.Gal ρ"],
         "there is a cuspidal unitary automorphic representation of GL_N whose parameters come from ρ."),
    ],
    AR + "Fam.Gal": [
        (1, 1, ["(ρ : Gal(AlgebraicClosure F/F) →* GL (Fin n) ℂ) (φ : Fam F n)"],
         "The family φ comes from the Galois representation ρ:"),
        (2, 4, ["(ι : AlgebraicClosure F →+* (lf v).Kb)", "(φ.fin v).N = 0", "(∀ z, ι (g z) = w.1.1 (ι z))",
                "(φ.fin v).ρ w * X.val = X.val * (ρ g).val"],
         "at every finite place, for every embedding of the algebraic closure of `F` into that of the local "
         "field, the parameter has `N` = 0 and its ρ is, up to one change of basis, ρ at the Galois element "
         "each Weil element restricts to;"),
        (5, 6, ["∀ θ : AlgebraicClosure F →+* ℂ", "(θ (g y) : Quaternion ℝ) * w.1.val = w.1.val * θ y",
                "φ.inf _ w (X.val *ᵥ z) = X.val *ᵥ (ρ g).val *ᵥ z"],
         "and at every complex embedding θ of the algebraic closure, the parameter at an element of the "
         "Weil group is, up to a change of basis, ρ at the Galois element that conjugation by it induces."),
    ],
    AR + "Rep.Unitary": [
        (1, 1, ["‖c‖ = 1", "rt (blockScalarDiagonal n z) φ - c • φ ∈ π.W"],
         "π has unitary central character: every scalar matrix acts by a number of absolute value 1, up to "
         "the smaller space. Nothing more is asked than of the centre."),
    ],
    RS + "blockScalarDiagonal": [
        (1, 2, ["diagonal fun a => if a.val < i then t else 1"],
         "The diagonal matrix with `t` in the first `i` places and 1 after; with `i` equal to `n`, the scalar "
         "matrix `t`."),
        (3, 4, ["diagonal_mul_diagonal"],
         "The proofs that the matrix with the inverse of `t` is its inverse. Not read."),
    ],
    AR + "rt": [
        (1, 1, ["fun g => φ (g * h)"],
         "Right translation of a function on a group by `h`."),
    ],
    RS + "Ad": [
        (1, 1, ["AdeleRing (𝓞 F) F"],
         "The adele ring of `F`."),
    ],
    "ArtinGalois.Head.M": [
        (1, 1, ["AutomorphicRepresentation.Rep.Rec rec"],
         "The relation used to match a representation with a family: the family is a family of parameters "
         "of the representation."),
    ],
    LC + "IsLocalLanglandsData": [
        (1, 1, ["IsArt a ∧ IsEps a ε ∧ IsLocalLanglandsCorrespondence a ε r"],
         "Local Langlands data: `a` is the Artin map, `ε` an ε-factor for it, and `r` a local Langlands "
         "correspondence for both."),
    ],
    LC + "IsArt": [
        (1, 1, ["Function.Surjective (a x)", "‖(a x w : x.K)‖ = (x.q : ℝ) ^ deg w"],
         "`a` is the Artin map: for each local field it is onto the nonzero elements, takes an element of "
         "degree d to an element of absolute value q^d,"),
        (2, 3, ["[IsAbelianGalois x.K L]", "(∀ z ∈ L, w.1.1 z = z) ↔ ∃ b : L, (a x w : x.K) = Algebra.norm x.K b"],
         "and for every finite abelian extension `L`, an element of the Weil group fixes `L` exactly when its "
         "image is a norm from `L`. The reciprocity law of local class field theory."),
    ],
    LC + "IsLocalLanglandsCorrespondence": [
        (1, 3, ["σ.Iso τ ↔ (r x n σ).Iso (r x n τ)", "∃ σ, (r x n σ).Iso V"],
         "`r` is a local Langlands correspondence: it is injective and surjective on isomorphism classes;"),
        (4, 6, ["((r x n σ).ρ w).det = ω (a x w)", "σ.IsDetCharacterTwist χ τ",
                "(χ (a x w) : ℂ) • (X.val * (r x n σ).ρ w)"],
         "the determinant of r(σ) is the central character of σ through the Artin map, and twisting σ by a "
         "character of the determinant twists r(σ) by that character through the Artin map;"),
        (7, 9, ["σ.IsDual τ → (r x n σ).IsDual (r x n τ)", "σ.Generic → τ.Generic",
                "HasLocalLAndEpsilonFactors D σ τ"],
         "duals go to duals, and a pair of generic representations has the L- and ε-factors of the tensor "
         "product of what `r` assigns to them;"),
        (10, 12, ["σ.SC ↔ (r x n σ).Irr", "IsQuotientOfInduced (fun _ : Fin (k + 1) => σ) (fun i => i - k / 2) τ",
                  "(r x m σ).IsSpecialTwist k (r x n τ)"],
         "the supercuspidal representations are those sent to irreducible ones, and the quotient of the "
         "representation induced from a segment of twists of a supercuspidal σ is sent to the special twist "
         "of r(σ);"),
        (13, 14, ["Antitone t", "IsEssentiallyDiscreteParameter (t i)", "WD.IsSum (fun i => r x _ (σ i)) 0 (r x n τ)"],
         "and the quotient of the representation induced from σ_i whose parameters r(σ_i) are essentially "
         "discrete, with decreasing exponents, is sent to the direct sum of the r(σ_i). The Langlands "
         "classification."),
    ],
    LC + "IsEps": [
        (1, 2, ["ε x D.ψ V.tr ≠ 0"],
         "`ε` is an ε-factor: it is never 0;"),
        (3, 4, ["U.tr = V.tr + V'.tr", "ε x D.ψ U.tr = ε x D.ψ V.tr * ε x D.ψ V'.tr"],
         "it is multiplicative when traces add;"),
        (5, 7, ["(∀ b, D'.ψ b = D.ψ (e.tr b))", "WD.IsInd (fun _ : Unit => e) (fun _ => V) U",
                "ε x D.ψ U.tr * ε y D'.ψ V'.tr = ε x D.ψ U'.tr * ε y D'.ψ V.tr"],
         "it is inductive in degree 0: for two representations of the same dimension over an extension and "
         "their inductions, the quotient of the ε-factors is the same above and below;"),
        (8, 9, ["(σ τ : Irr x 1)", "τ.IsCentralCharacter 1", "(V.ρ w).det = χ (a x w)",
                "fun s => ε x D.ψ (V.tr * nrm s)"],
         "and for a character of GL_1 it is the ε-factor of the local functional equation of that character "
         "against the trivial one, as in Tate's thesis."),
    ],
    LC + "ArtinMapFamily": [
        (1, 1, ["∀ x : LF, x.W →* x.Kˣ"],
         "A candidate Artin map: for each local field, a homomorphism from its Weil group to its nonzero "
         "elements."),
    ],
    LC + "LF.W": [
        (1, 2, ["Subgroup ((x.Kb ≃ₐ[x.K] x.Kb) × Multiplicative ℤ)", "w.2 = .ofAdd 1",
                "ζ ^ x.q ^ m = ζ → w.1 ζ = ζ ^ x.q"],
         "The Weil group: the subgroup of the Galois group times ℤ generated by the pairs (σ, 1) in which σ "
         "raises to the power q every root of unity of order prime to the residue characteristic. The "
         "poster reads: the pairs (σ, d) with σ acting on the residue field as the d-th power of Frobenius."),
    ],
    LC + "LF.q": [
        (1, 1, ["Ideal.absNorm x.v.asIdeal"],
         "The number of elements of the residue field."),
    ],
    LC + "LF.Kb": [
        (1, 1, ["AlgebraicClosure x.K"],
         "An algebraic closure of the local field."),
    ],
    LC + "LF.K": [
        (1, 1, ["x.v.adicCompletion x.F"],
         "The local field: the completion of the number field at the place."),
    ],
    LC + "instFieldF": [
        (1, 1, ["Field x.F := x.fld"],
         "The number field of an `LF` is a field, by the structure's own field."),
    ],
    LC + "LF": [
        (1, 5, ["structure LF", "[nf : NumberField F]", "v : RamanujanSelberg.Pl F"],
         "A local field, as the text gives one: a number field and a finite place of it."),
    ],
    LC + "EpsilonFactorFunction": [
        (1, 1, ["∀ x : LF, AddChar x.K Circle → (x.W → ℂ) → ℂ"],
         "A candidate ε-factor: for each local field, a complex number for an additive character and a "
         "function on the Weil group, to be used on traces of representations."),
    ],
    LC + "Rec": [
        (1, 1, ["∀ x n, Irr x n → WD x n"],
         "A candidate local correspondence: for each local field and each `n`, a Weil–Deligne representation "
         "of dimension `n` for each irreducible representation of GL_n."),
    ],
    LC + "Irr": [
        (1, 5, ["structure Irr (x : LF) (n : ℕ)", "V : Type", "π : Representation ℂ (x.G n) V"],
         "An irreducible representation of GL_n of the local field: a complex vector space `V` on which the "
         "group acts linearly,"),
        (6, 7, ["∀ a, IsOpen {g | π g a = a}", "π.IsIrreducible"],
         "smooth, every vector being fixed by an open subgroup, and irreducible."),
    ],
    LC + "WD": [
        (1, 3, ["structure WD (x : LF) (n : ℕ)", "ρ : x.W →* Mat n", "N : Mat n"],
         "A Weil–Deligne representation of dimension `n`: a multiplicative map ρ from the Weil group to "
         "matrices and a matrix `N`,"),
        (4, 5, ["IsOpen {w | ρ w = 1}", "IsNilpotent N"],
         "with ρ trivial on an open subgroup and `N` nilpotent,"),
        (6, 7, ["ρ w * N = nrm 1 w • (N * ρ w)", "Module.End.IsSemisimple (ρ w).mulVecLin"],
         "ρ(w)·N = q^(deg w)·N·ρ(w), and every ρ(w) semisimple: Frobenius-semisimple."),
    ],
}


def build():
    return interpreting.build(types.SimpleNamespace(
        ID=ID, GATE=GATE, COUNTS=COUNTS, READ_IN=READ_IN, STATEMENTS=STATEMENTS, SUMMARY=SUMMARY, READING=READING))
