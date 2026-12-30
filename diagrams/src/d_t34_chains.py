"""T34 — The other chains, gate by gate: the statements of the gates below the first under six theorems.

T32 quotes the nine gates 23 theorems share and only the first gate of each other chain. Here the five other
chains are followed down: each gate's statement quoted from its file at the pinned commit, with what it takes to
state it (`lean-gates.json`) and whether its proof names the next gate. The build fails if a chain in
`lean-traces.json` is no longer these gates, or a gate's file, line or statement differs from what is recorded."""
import gating
import gln
import lib
import tracing
from gln import num
from lib import Canvas

ID, SLUG = "T34", "chains"

W = 3000
G = 32
QUOTE_MAX = 6           # at most this many lines of a statement are quoted

# Each chain drawn, by its first gates (T32 quotes those): the number of gates below them.
CHAIN = {
    "PCurvatureTheory.grothendieck":
        10,
    "GaussianFoundations.Points.main":
        10,
    "AbelianMotives.shtukas":
        16,
    "MainClauses.ArithmeticGeometry.Ring.monodromy":
        14,
    "ArthurParameters.ramanujan_conjecture_arthur_form ArthurParameters.generic_tempered_of_iwahori_fixed":
        23,
}
# Each gate drawn that the project declares: its file, line, lines of statement, sha256[:12] of the statement.
STATEMENTS = {
    "PCurvatureTheory.Units.grothendieck":
        ("PCurvature/Conditional.lean", 13, 1, "46daf0c5a259"),
    "PCurvatureTheory.Hull.theoremK":
        ("PCurvature/Hull/Main.lean", 8, 1, "dd5df7260f13"),
    "PCurvatureTheory.Hull.wordsOne":
        ("PCurvature/Hull/Infinity/Main.lean", 69, 1, "32b18d6f85a7"),
    "PCurvatureTheory.Hull.Infinity.Graded.near":
        ("PCurvature/Hull/Infinity/Main.lean", 36, 5, "c6e621332137"),
    "PCurvatureTheory.Hull.Infinity.Graded.of_descends":
        ("PCurvature/Hull/Infinity/Transport.lean", 85, 5, "5b69a5290ecf"),
    "PCurvatureTheory.Hull.Infinity.Graded.deep":
        ("PCurvature/Hull/Infinity/Core.lean", 90, 3, "547d5c562a16"),
    "PCurvatureTheory.Hull.Infinity.exists_typical":
        ("PCurvature/Hull/Infinity/Atoms.lean", 42, 1, "325d6a122fb5"),
    "QuaternionForms.Disc.exists_obeys":
        ("GaussianModel/QuaternionForms/Position/Charts.lean", 80, 1, "a89c40b62efd"),
    "QuaternionForms.Position.exists_calculus":
        ("GaussianModel/QuaternionForms/Position/Variety/Poisson.lean", 125, 3, "b55755664727"),
    "QuaternionForms.Walls.IsMeasureOn.map":
        ("GaussianModel/QuaternionForms/Walls/Smooth/Measures.lean", 77, 2, "b99aeae6b27d"),
    "GaussianFoundations.Points.zerosArePoints":
        ("GaussianModel/RationalPoints/Main.lean", 8, 1, "e3e5f2ceec99"),
    "GaussianFoundations.Points.Construction.zerosAreIsotropic":
        ("GaussianModel/RationalPoints/Construction/Main.lean", 50, 1, "7a9d2867c031"),
    "GaussianFoundations.Points.Construction.theorem12_4":
        ("GaussianModel/RationalPoints/Construction/Main.lean", 43, 1, "3dc24ed789d5"),
    "GaussianFoundations.Points.Construction.hasSource_of_scene":
        ("GaussianModel/RationalPoints/Construction/Main.lean", 34, 1, "2da4780f93a2"),
    "GaussianFoundations.Points.Construction.hasSource_of_link":
        ("GaussianModel/RationalPoints/Construction/Main.lean", 19, 4, "012fe9fefbff"),
    "GaussianFoundations.Points.Construction.Flat.Stages.Triple.identities":
        ("GaussianModel/RationalPoints/Construction/BellInequality/GradedSheaves/MeanValue.lean", 52, 8, "861de6810eae"),
    "GaussianFoundations.Points.Construction.Poincare.Pair.Bell.identities":
        ("GaussianModel/RationalPoints/Construction/Poincare/Main.lean", 100, 2, "8e059338ddd6"),
    "GaussianFoundations.Points.Construction.Poincare.Pair.exists_isDensity":
        ("GaussianModel/RationalPoints/Construction/Poincare/QuadraticConstantTerm.lean", 119, 1, "dce96a2291c7"),
    "GaussianFoundations.Points.Construction.Poincare.exists_density":
        ("GaussianModel/RationalPoints/Construction/Poincare/EventDensity.lean", 55, 4, "555bd228bd80"),
    "GaussianFoundations.Points.Construction.Poincare.exists_bounded_density":
        ("GaussianModel/RationalPoints/Construction/Poincare/EventDensity.lean", 34, 2, "40d43bcffb1a"),
    "AbelianMotives.base_exists":
        ("Motives/AbelianVarieties/BaseExistence/Main.lean", 13, 1, "aaf5ba00839a"),
    "AbelianMotives.BaseExistence₄.exists_zoned_saturated_hasCurve_spread":
        ("Motives/AbelianVarieties/BaseExistence/ExtensionWithZones.lean", 39, 2, "e99294d152e5"),
    "AbelianMotives.BaseExistence₄.spread_of_periods":
        ("Motives/AbelianVarieties/BaseExistence/ClosedOrbits.lean", 105, 2, "a14d5ccd7af5"),
    "AbelianMotives.BaseExistence₄.ord_eq_base":
        ("Motives/AbelianVarieties/BaseExistence/ClosedOrbits.lean", 87, 1, "487eb34aec26"),
    "FormsAsCovers.Graph.Base.isSteady_prime":
        ("GaussianModel/FormsAsCovers/ShtukaGraph/RankOneUnits/OrdinaryPrimesClosedOrbits.lean", 43, 1, "5e34fa7317dd"),
    "FormsAsCovers.Graph.Base.exists_zeros_prime":
        ("GaussianModel/FormsAsCovers/ShtukaGraph/RankOneUnits/OrdinaryPrimesClosedOrbits.lean", 21, 2, "331fcfabc368"),
    "FormsAsCovers.Graph.Base.exists_imitation":
        ("GaussianModel/FormsAsCovers/ShtukaGraph/RankOneUnits/AnomaliesEqualLegs.lean", 41, 1, "b44646d2c827"),
    "FormsAsCovers.Graph.Base.frequently_nearAt":
        ("GaussianModel/FormsAsCovers/ShtukaGraph/RankOneUnits/AnomaliesEqualLegs.lean", 15, 2, "a82fa06681dd"),
    "Grand.Sht.exists_units":
        ("GaussianModel/AllRanks/ModeratePlaces/NumberFieldShtukas.lean", 74, 1, "56157dd64330"),
    "Grand.hasFarUnits":
        ("GaussianModel/AllRanks/Units/Main.lean", 66, 1, "a39e914c484a"),
    "Grand.Stage.exists_lens":
        ("GaussianModel/AllRanks/Units/Main.lean", 51, 1, "67c60bc2dc60"),
    "Grand.Stage.exists_first":
        ("GaussianModel/AllRanks/Units/Main.lean", 41, 1, "e5beaceadd30"),
    "Grand.FarHeight.hasCross":
        ("GaussianModel/AllRanks/Twisted/Main.lean", 32, 1, "b51302b32127"),
    "Grand.Twisted.hasLang":
        ("GaussianModel/AllRanks/Twisted/Main.lean", 25, 1, "5bf57185013a"),
    "Grand.Twisted.hasLang_of":
        ("GaussianModel/AllRanks/Twisted/Lang/Main.lean", 120, 2, "bbaba2602e28"),
    "Grand.Twisted.Setting.isCross":
        ("GaussianModel/AllRanks/Twisted/Lang/DiagonalFactors.lean", 207, 3, "983e5fd3df93"),
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.nonempty_frame":
        ("Results/Clauses/PadicHodgeTheory/PeriodRings/MonodromyTheorem.lean", 174, 1, "646ed93c80f4"),
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.exists_fixes":
        ("Results/Clauses/PadicHodgeTheory/PeriodRings/MonodromyTheorem.lean", 150, 2, "46e5f5aa5e8e"),
    "ReciprocityAllWeights.EtaleCohomologyOfVarieties.DeRhamComparison.BergerDeRhamPotSemistable.exists_isPeriods":
        ("Reciprocity/AllWeights/PadicHodgeTheory/DeRhamComparison/SemistablePeriodsQuotient.lean", 31, 3, "8676140d4222"),
    "FontaineMazurTheory.Local.Periods.Range.exists_semistable":
        ("Reciprocity/FontaineMazur/Local/Periods/HodgeTateRange/Semistable.lean", 169, 6, "edab4a53a7fc"),
    "PeriodRingTheory.plus_split":
        ("PadicHodgeTheory/PeriodRings/PeriodRingProperties.lean", 95, 2, "f48e597d32ae"),
    "PeriodRingTheory.exists_split":
        ("PadicHodgeTheory/PeriodRings/LatticeSplitting.lean", 183, 4, "282d6b3bf37d"),
    "PeriodRingTheory.exists_approx":
        ("PadicHodgeTheory/PeriodRings/LatticeSplitting.lean", 31, 3, "6d7ed98940e2"),
    "PeriodRingTheory.exists_eigen_lim":
        ("PadicHodgeTheory/PeriodRings/UltralimitLatticeEigenvectors.lean", 80, 11, "c4f8ca4ef453"),
    "PeriodRingTheory.exists_eigen":
        ("PadicHodgeTheory/PeriodRings/FrobeniusEigenbasis.lean", 52, 6, "afdf903c2c6d"),
    "PeriodRingTheory.exists_eigenbasis":
        ("PadicHodgeTheory/PeriodRings/GaussNormCompletion.lean", 763, 4, "dbf842c41f01"),
    "ArthurParameters.Cut.goodAveraging":
        ("GaussianModel/ArthurParameters/Degeneration/Orbifold/SquareAveraging.lean", 7, 1, "527da84933a9"),
    "ArthurParameters.Tower.nearFibres":
        ("GaussianModel/ArthurParameters/Tower/Main.lean", 18, 3, "64f48a4b1a3c"),
    "ArthurParameters.Tower.nearFibres'":
        ("GaussianModel/ArthurParameters/Tower/Main.lean", 13, 3, "44d1d40ce8d7"),
    "ArthurParameters.Tower.nearFibres_of":
        ("GaussianModel/ArthurParameters/Tower/NearFibres.lean", 93, 1, "8d29237754a4"),
    "ArthurParameters.Tower.exists_near":
        ("GaussianModel/ArthurParameters/Tower/NearFibres.lean", 37, 3, "09d981d2c3e5"),
    "ArthurParameters.Tower.matches'":
        ("GaussianModel/ArthurParameters/Tower/Matching/Main.lean", 51, 2, "519b1ffef5c1"),
    "ArthurParameters.Tower.Match.exists_parts":
        ("GaussianModel/ArthurParameters/Tower/Matching/ArcCount.lean", 78, 7, "a41988ebabe7"),
    "ArthurParameters.Tower.Match.exists_links":
        ("GaussianModel/ArthurParameters/Tower/Matching/Links.lean", 55, 7, "090fd87eaa06"),
    "ArthurParameters.Tower.Match.Uniform.exists_linked":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 166, 7, "1eec9dd5f165"),
    "ArthurParameters.Tower.Match.Uniform.exists_cube":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 137, 4, "a76ae831676c"),
    "ArthurParameters.Tower.Match.Uniform.exists_line":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 112, 3, "30585247de68"),
    "ArthurParameters.Tower.Match.Uniform.exists_step":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 90, 5, "33aea129da40"),
    "ArthurParameters.Tower.Match.Uniform.exists_matching":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 55, 6, "e00722b7fd1d"),
    "ArthurParameters.Tower.Match.Uniform.pigeonhole":
        ("GaussianModel/ArthurParameters/Tower/Matching/UniformLinks.lean", 18, 6, "afcc0761051f"),
    "RamanujanBound.Pigeon.related":
        ("GaussianModel/Ramanujan/Pigeonhole/GeneralRanks.lean", 163, 4, "3aa7b0450565"),
    "RamanujanBound.Pigeon.related_equal":
        ("GaussianModel/Ramanujan/Pigeonhole/EqualRanks.lean", 68, 3, "771b0d800347"),
    "RamanujanBound.Pigeon.means_of_perms":
        ("GaussianModel/Ramanujan/Pigeonhole/EqualRanks.lean", 30, 4, "14a77b0686b4"),
    "RamanujanBound.Pigeon.theorem_5_1":
        ("GaussianModel/Ramanujan/Pigeonhole/LetterMeans.lean", 57, 4, "ebd95c6f1481"),
    "RamanujanBound.Pigeon.hallData":
        ("GaussianModel/Ramanujan/Pigeonhole/HallSubspaces.lean", 134, 1, "478b08005e26"),
    "RamanujanBound.Pigeon.hallData_of_flag":
        ("GaussianModel/Ramanujan/Pigeonhole/HallSubspaces.lean", 72, 3, "5664bc937e90"),
    "RamanujanBound.Pigeon.exists_stack":
        ("GaussianModel/Ramanujan/Pigeonhole/HallSubspaces.lean", 13, 4, "a267a820322e"),
    "GaussianFoundations.Galois.SubField.HasPackings.exists_isUniform":
        ("GaussianModel/MaassForms/RichFields/Stack.lean", 50, 2, "3c4d9a821bea"),
    "GaussianFoundations.Galois.SubField.HasPackings.exists_label":
        ("GaussianModel/Foundations/Galois/Label/Haar.lean", 98, 3, "d236290a58cf"),
}
# The gates drawn that the library declares: no file of the project is read for them.
ABSENT = ["PiLp.pseudoEmetricAux", "PiLp.pseudoEmetricAux._proof_2", "ENNReal.Lp_add_le", "NNReal.Lp_add_le"]
# What it takes to state each gate drawn: declarations, the project's among them, steps deep.
UNDER = {
    "PCurvatureTheory.Units.grothendieck":
        (5132, 33, 23),
    "PCurvatureTheory.Hull.theoremK":
        (6102, 30, 21),
    "PCurvatureTheory.Hull.wordsOne":
        (4818, 37, 20),
    "PCurvatureTheory.Hull.Infinity.Graded.near":
        (5271, 53, 20),
    "PCurvatureTheory.Hull.Infinity.Graded.of_descends":
        (7541, 534, 26),
    "PCurvatureTheory.Hull.Infinity.Graded.deep":
        (7498, 501, 26),
    "PCurvatureTheory.Hull.Infinity.exists_typical":
        (4875, 89, 18),
    "QuaternionForms.Disc.exists_obeys":
        (4263, 144, 23),
    "QuaternionForms.Position.exists_calculus":
        (6860, 707, 22),
    "QuaternionForms.Walls.IsMeasureOn.map":
        (3187, 2, 28),
    "GaussianFoundations.Points.zerosArePoints":
        (2231, 21, 16),
    "GaussianFoundations.Points.Construction.zerosAreIsotropic":
        (3044, 115, 17),
    "GaussianFoundations.Points.Construction.theorem12_4":
        (3029, 102, 16),
    "GaussianFoundations.Points.Construction.hasSource_of_scene":
        (5442, 348, 19),
    "GaussianFoundations.Points.Construction.hasSource_of_link":
        (5945, 419, 17),
    "GaussianFoundations.Points.Construction.Flat.Stages.Triple.identities":
        (5117, 286, 17),
    "GaussianFoundations.Points.Construction.Poincare.Pair.Bell.identities":
        (5722, 343, 18),
    "GaussianFoundations.Points.Construction.Poincare.Pair.exists_isDensity":
        (3874, 128, 17),
    "GaussianFoundations.Points.Construction.Poincare.exists_density":
        (3631, 0, 25),
    "GaussianFoundations.Points.Construction.Poincare.exists_bounded_density":
        (3631, 0, 25),
    "AbelianMotives.base_exists":
        (3, 2, 2),
    "AbelianMotives.BaseExistence₄.exists_zoned_saturated_hasCurve_spread":
        (5411, 531, 21),
    "AbelianMotives.BaseExistence₄.spread_of_periods":
        (4500, 279, 28),
    "AbelianMotives.BaseExistence₄.ord_eq_base":
        (4765, 461, 27),
    "FormsAsCovers.Graph.Base.isSteady_prime":
        (2834, 286, 16),
    "FormsAsCovers.Graph.Base.exists_zeros_prime":
        (2743, 242, 17),
    "FormsAsCovers.Graph.Base.exists_imitation":
        (7738, 446, 22),
    "FormsAsCovers.Graph.Base.frequently_nearAt":
        (7741, 446, 22),
    "Grand.Sht.exists_units":
        (2735, 266, 16),
    "Grand.hasFarUnits":
        (137, 10, 11),
    "Grand.Stage.exists_lens":
        (9180, 798, 24),
    "Grand.Stage.exists_first":
        (10472, 1163, 22),
    "Grand.FarHeight.hasCross":
        (10550, 1198, 21),
    "Grand.Twisted.hasLang":
        (10262, 1032, 20),
    "Grand.Twisted.hasLang_of":
        (10162, 930, 20),
    "Grand.Twisted.Setting.isCross":
        (9446, 584, 21),
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.nonempty_frame":
        (6905, 168, 22),
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.exists_fixes":
        (8288, 590, 20),
    "ReciprocityAllWeights.EtaleCohomologyOfVarieties.DeRhamComparison.BergerDeRhamPotSemistable.exists_isPeriods":
        (7355, 341, 18),
    "FontaineMazurTheory.Local.Periods.Range.exists_semistable":
        (7660, 505, 20),
    "PeriodRingTheory.plus_split":
        (7509, 423, 18),
    "PeriodRingTheory.exists_split":
        (5991, 230, 22),
    "PeriodRingTheory.exists_approx":
        (5944, 231, 22),
    "PeriodRingTheory.exists_eigen_lim":
        (4987, 209, 18),
    "PeriodRingTheory.exists_eigen":
        (4228, 128, 13),
    "PeriodRingTheory.exists_eigenbasis":
        (3961, 129, 15),
    "PiLp.pseudoEmetricAux":
        (842, 0, 17),
    "PiLp.pseudoEmetricAux._proof_2":
        (2232, 0, 21),
    "ENNReal.Lp_add_le":
        (1730, 0, 20),
    "NNReal.Lp_add_le":
        (1677, 0, 18),
    "ArthurParameters.Cut.goodAveraging":
        (1, 1, 1),
    "ArthurParameters.Tower.nearFibres":
        (5555, 382, 19),
    "ArthurParameters.Tower.nearFibres'":
        (5555, 382, 19),
    "ArthurParameters.Tower.nearFibres_of":
        (5900, 393, 18),
    "ArthurParameters.Tower.exists_near":
        (5503, 392, 18),
    "ArthurParameters.Tower.matches'":
        (7643, 814, 22),
    "ArthurParameters.Tower.Match.exists_parts":
        (7288, 943, 17),
    "ArthurParameters.Tower.Match.exists_links":
        (4425, 220, 17),
    "ArthurParameters.Tower.Match.Uniform.exists_linked":
        (2791, 189, 17),
    "ArthurParameters.Tower.Match.Uniform.exists_cube":
        (2520, 161, 17),
    "ArthurParameters.Tower.Match.Uniform.exists_line":
        (2514, 162, 17),
    "ArthurParameters.Tower.Match.Uniform.exists_step":
        (2594, 175, 17),
    "ArthurParameters.Tower.Match.Uniform.exists_matching":
        (2579, 196, 17),
    "ArthurParameters.Tower.Match.Uniform.pigeonhole":
        (2728, 179, 17),
    "RamanujanBound.Pigeon.related":
        (2531, 163, 17),
    "RamanujanBound.Pigeon.related_equal":
        (2803, 165, 17),
    "RamanujanBound.Pigeon.means_of_perms":
        (3209, 251, 17),
    "RamanujanBound.Pigeon.theorem_5_1":
        (3423, 254, 17),
    "RamanujanBound.Pigeon.hallData":
        (1771, 90, 12),
    "RamanujanBound.Pigeon.hallData_of_flag":
        (4458, 183, 27),
    "RamanujanBound.Pigeon.exists_stack":
        (5030, 194, 20),
    "GaussianFoundations.Galois.SubField.HasPackings.exists_isUniform":
        (4155, 64, 20),
    "GaussianFoundations.Galois.SubField.HasPackings.exists_label":
        (1345, 63, 19),
}
# For each gate drawn but the last of its chain: the line of its proof that names the next gate, or None.
CALLS = {
    "PCurvatureTheory.Units.grothendieck":
        16,
    "PCurvatureTheory.Hull.theoremK":
        10,
    "PCurvatureTheory.Hull.wordsOne":
        85,
    "PCurvatureTheory.Hull.Infinity.Graded.near":
        58,
    "PCurvatureTheory.Hull.Infinity.Graded.of_descends":
        106,
    "PCurvatureTheory.Hull.Infinity.Graded.deep":
        93,
    "PCurvatureTheory.Hull.Infinity.exists_typical":
        None,
    "QuaternionForms.Disc.exists_obeys":
        83,
    "QuaternionForms.Position.exists_calculus":
        None,
    "GaussianFoundations.Points.zerosArePoints":
        8,
    "GaussianFoundations.Points.Construction.zerosAreIsotropic":
        52,
    "GaussianFoundations.Points.Construction.theorem12_4":
        47,
    "GaussianFoundations.Points.Construction.hasSource_of_scene":
        40,
    "GaussianFoundations.Points.Construction.hasSource_of_link":
        None,
    "GaussianFoundations.Points.Construction.Flat.Stages.Triple.identities":
        None,
    "GaussianFoundations.Points.Construction.Poincare.Pair.Bell.identities":
        104,
    "GaussianFoundations.Points.Construction.Poincare.Pair.exists_isDensity":
        122,
    "GaussianFoundations.Points.Construction.Poincare.exists_density":
        62,
    "AbelianMotives.base_exists":
        14,
    "AbelianMotives.BaseExistence₄.exists_zoned_saturated_hasCurve_spread":
        46,
    "AbelianMotives.BaseExistence₄.spread_of_periods":
        107,
    "AbelianMotives.BaseExistence₄.ord_eq_base":
        94,
    "FormsAsCovers.Graph.Base.isSteady_prime":
        44,
    "FormsAsCovers.Graph.Base.exists_zeros_prime":
        29,
    "FormsAsCovers.Graph.Base.exists_imitation":
        43,
    "FormsAsCovers.Graph.Base.frequently_nearAt":
        20,
    "Grand.Sht.exists_units":
        None,
    "Grand.hasFarUnits":
        70,
    "Grand.Stage.exists_lens":
        54,
    "Grand.Stage.exists_first":
        45,
    "Grand.FarHeight.hasCross":
        42,
    "Grand.Twisted.hasLang":
        26,
    "Grand.Twisted.hasLang_of":
        145,
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.nonempty_frame":
        177,
    "MainClauses.ArithmeticGeometry.Ring.Monodromy.exists_fixes":
        156,
    "ReciprocityAllWeights.EtaleCohomologyOfVarieties.DeRhamComparison.BergerDeRhamPotSemistable.exists_isPeriods":
        34,
    "FontaineMazurTheory.Local.Periods.Range.exists_semistable":
        193,
    "PeriodRingTheory.plus_split":
        102,
    "PeriodRingTheory.exists_split":
        187,
    "PeriodRingTheory.exists_approx":
        59,
    "PeriodRingTheory.exists_eigen_lim":
        106,
    "PeriodRingTheory.exists_eigen":
        84,
    "PeriodRingTheory.exists_eigenbasis":
        None,
    "PiLp.pseudoEmetricAux":
        None,
    "PiLp.pseudoEmetricAux._proof_2":
        None,
    "ENNReal.Lp_add_le":
        None,
    "ArthurParameters.Cut.goodAveraging":
        25,
    "ArthurParameters.Tower.nearFibres":
        21,
    "ArthurParameters.Tower.nearFibres'":
        16,
    "ArthurParameters.Tower.nearFibres_of":
        94,
    "ArthurParameters.Tower.exists_near":
        46,
    "ArthurParameters.Tower.matches'":
        65,
    "ArthurParameters.Tower.Match.exists_parts":
        89,
    "ArthurParameters.Tower.Match.exists_links":
        None,
    "ArthurParameters.Tower.Match.Uniform.exists_linked":
        180,
    "ArthurParameters.Tower.Match.Uniform.exists_cube":
        141,
    "ArthurParameters.Tower.Match.Uniform.exists_line":
        116,
    "ArthurParameters.Tower.Match.Uniform.exists_step":
        96,
    "ArthurParameters.Tower.Match.Uniform.exists_matching":
        65,
    "ArthurParameters.Tower.Match.Uniform.pigeonhole":
        28,
    "RamanujanBound.Pigeon.related":
        174,
    "RamanujanBound.Pigeon.related_equal":
        85,
    "RamanujanBound.Pigeon.means_of_perms":
        38,
    "RamanujanBound.Pigeon.theorem_5_1":
        64,
    "RamanujanBound.Pigeon.hallData":
        140,
    "RamanujanBound.Pigeon.hallData_of_flag":
        85,
    "RamanujanBound.Pigeon.exists_stack":
        None,
    "GaussianFoundations.Galois.SubField.HasPackings.exists_isUniform":
        53,
}


def read(g, A, GA):
    first = tracing.first_gates(A)
    common = max(first, key=lambda k: (len(first[k]), k))
    shared = [c["name"] for c in A["traces"][first[common][0]]["gates"]["chain"]]
    chains = []                                             # (first gates, theorems, the gates below)
    for t in g.theorems:
        ch = A["traces"][t.name]["gates"]["chain"]
        if ch[0]["name"] in shared or ch[0]["name"].startswith(gln.NS + "."):
            continue
        below = ch[1:]
        same = next((x for x in chains if [c["name"] for c in x[2]] == [c["name"] for c in below]), None)
        if same:
            same[0].append(ch[0]["name"])
            same[1].append(t.name)
        else:
            chains.append(([ch[0]["name"]], [t.name], below))
    decls, calls = {}, {}
    for _, _, below in chains:
        for c in below:
            if c["project"]:
                decls[c["name"]] = gln.read_decl(c["where"], c["name"])
        for c, nx in zip(below, below[1:]):
            d = decls.get(c["name"])
            if d is None:
                calls[c["name"]] = None
                continue
            w = gating.word(nx["name"])
            hit = next((k for k, ln in enumerate(d.proof) if w.search(ln)), None)
            calls[c["name"]] = None if hit is None else d.proof_line + hit
    return chains, decls, calls


def check(GA, chains, decls, calls):
    got = {" ".join(f): len(below) for f, _, below in chains}
    if got != CHAIN or list(got) != list(CHAIN):
        raise ValueError(f"T34: the chains are {got}, CHAIN says {CHAIN}: re-read the bands")
    st = {n: (d.path, d.line, len(d.statement), gating.digest(d.statement)) for n, d in decls.items()}
    if st != STATEMENTS or list(st) != list(STATEMENTS):
        diff = [n for n in list(st) + [k for k in STATEMENTS if k not in st] if st.get(n) != STATEMENTS.get(n)]
        raise ValueError(f"T34: the statements of {diff} are now {[st.get(n) for n in diff]}, STATEMENTS says "
                         f"{[STATEMENTS.get(n) for n in diff]}: re-read what the poster quotes")
    lib_gates = [c["name"] for _, _, below in chains for c in below if not c["project"]]
    if lib_gates != ABSENT:
        raise ValueError(f"T34: the gates the library declares are {lib_gates}, ABSENT says {ABSENT}")
    under = {c["name"]: tuple(GA["gates"][c["name"]]["to_state"][k] for k in ("all", "project", "depth"))
             for _, _, below in chains for c in below}
    if under != UNDER:
        diff = sorted(n for n in set(under) | set(UNDER) if under.get(n) != UNDER.get(n))
        raise ValueError(f"T34: what it takes to state {diff} is now {[under.get(n) for n in diff]}, UNDER says "
                         f"{[UNDER.get(n) for n in diff]}")
    if calls != CALLS:
        diff = sorted(n for n in set(calls) | set(CALLS) if calls.get(n) != CALLS.get(n))
        raise ValueError(f"T34: the lines naming the next gate of {diff} are now {[calls.get(n) for n in diff]}, "
                         f"CALLS says {[CALLS.get(n) for n in diff]}")
    for _, _, below in chains:
        for c, nx in zip(below, below[1:]):
            if calls[c["name"]] is not None and nx["distance"] != c["distance"] + 1:
                raise ValueError(f"T34: the proof of {c['name']} names the next gate on line {calls[c['name']]} "
                                 f"and the export puts it {nx['distance'] - c['distance']} references below: "
                                 "band 6 says a gate named is one reference below")


def build():
    g = gln.load()
    A = gln.load_traces(g)
    GA = gln.load_gates(g, A)
    chains, decls, calls = read(g, A, GA)
    check(GA, chains, decls, calls)
    IDS = tracing.ids(g)
    n_gates = sum(len(b) for _, _, b in chains)
    c = Canvas(ID, f"The other chains, gate by gate: the {n_gates} gates below the first under "
               f"{sum(len(t) for _, t, _ in chains)} theorems, as their files state them",
               "`T31` draws six chains of gates; `T32` quotes the one 23 theorems share and the first gate of each "
               f"other. Here the other {len(chains)} chains are followed down, one band each: every gate's "
               f"statement quoted from its file (at most {QUOTE_MAX} lines of it), what it takes to state it, and "
               "the line of its proof that names the next gate. **A statement is quoted as its author wrote it: "
               "the variables it uses and the names it mentions are declared elsewhere, so no card says what a "
               "statement means.** " + gln.NOT_BUILT,
               W, f"The files of `{gln.REPO}` at {gln.short(g.commit)}, each read from git at that commit; a "
               f"declaration and its statement are {gln.LEXICAL}. Which declarations are gates: "
               "`diagrams/src/lean-traces.json`. What it takes to state one: `diagrams/src/lean-gates.json`.",
               state=f"State drawn: {gln.REPO} at {gln.short(g.commit)}")
    X0, WW = c.x0, c.x1 - c.x0
    y = c.y
    LEAD = 19
    cw = (WW - G) / 2

    def card(x, yy, cd, k, n, nx, draw=True):
        d = decls.get(cd["name"])
        s = GA["gates"][cd["name"]]["to_state"]
        shown = min(len(d.statement), QUOTE_MAX) if d else 0
        foot = []
        if d:
            more = len(d.statement) - shown
            if more:
                foot.append(f"The statement is {len(d.statement)} lines; the first {shown} are quoted.")
        else:
            foot.append("The library declares it: no file of the project states it, and none is read for it.")
        foot.append(f"To state it: {num(s['all'])} declarations, {num(s['project'])} of the project, {s['depth']} "
                    "steps deep.")
        call = None
        if nx is not None:
            if calls[cd["name"]] is not None:
                call = calls[cd["name"]]
            elif nx["distance"] == cd["distance"] + 1:
                foot.append("Its proof does not name the next gate; by the export it refers to it." if d else
                            "By the export it refers to the next gate.")
            else:
                foot.append(f"Its proof does not name the next gate, which is {nx['distance'] - cd['distance']} "
                            "references further down.")
        h = 16 + 22 + 22 + (shown * LEAD + 8 + 12 if d else 0) + (len(foot) + (1 if call else 0)) * 20 + 6
        if not draw:
            return h
        acc = "blue" if d else "grey"
        c.rect(x, yy, cw, h, acc)
        c.add(lib.render_line(x + 16, yy + 28, [(gln.fit(cd["name"], cw - 32, 15), "mb", None)], 15, acc))
        head = f"gate {k} of {n} below the first · stands before {num(cd['gates'])} declarations"
        if d:
            head += f" · `{d.kind}` · " + gln.at(d.path, d.line, text=f"{d.path}:{d.line}")
        c.text(x + 16, yy + 50, head, 12.5, "muted")
        fy = yy + 72
        if d:
            gating.well(c, x + 16, yy + 60, cw - 32, shown)
            gating.quote(c, x + 28, yy + 76, d.path, d.line, d.statement[:shown], cw - 56)
            fy = yy + 60 + shown * LEAD + 8 + 24
        if call:
            lab = f"Its proof names the next gate on line {call}:"
            c.text(x + 16, fy, lab, 12.5, "muted")
            off = lib.text_width(lab, 12.5) + 10
            src = gln.source(d.path).split("\n")[call - 1].strip()
            c.add(lib.render_line(x + 16 + off, fy, [(gln.fit(src, cw - 48 - off, 12), "m",
                                                      "@" + gln.url(d.path, call))], 12, "ink"))
            fy += 20
        for s in foot:
            c.text(x + 16, fy, s, 12.5, "muted")
            fy += 20
        return h

    for b, (firsts, ths, below) in enumerate(chains, 1):
        who = " and ".join(f"`{IDS[t]}` `{t}`" for t in ths)
        y += c.heading(X0, y, f"{b}. Under {' and '.join(ths)}: {len(below)} gates below "
                       + ("the first" if len(firsts) == 1 else "their first gates"))
        c.text(X0, y, f"The chain of {who}, below " + " and ".join(f"`{f}`" for f in firsts)
               + " (quoted in `T32`). Read across, then down: each gate is the largest gate under the one before.",
               13, "muted")
        y += 22
        for i in range(0, len(below), 2):
            row = below[i:i + 2]
            hs = [card(0, 0, cd, i + j + 1, len(below), below[i + j + 1] if i + j + 1 < len(below) else None,
                       draw=False) for j, cd in enumerate(row)]
            for j, cd in enumerate(row):
                card(X0 + j * (cw + G), y, cd, i + j + 1, len(below),
                     below[i + j + 1] if i + j + 1 < len(below) else None)
            y += max(hs) + 16
        y += 18

    # ---- how to read
    y += c.heading(X0, y, f"{len(chains) + 1}. How to read these")
    third = (WW - 2 * G) / 3
    pairs = [(cd, nx) for _, _, below in chains for cd, nx in zip(below, below[1:])]
    named = sum(1 for cd, _ in pairs if calls[cd["name"]] is not None)
    direct = sum(1 for cd, nx in pairs if nx["distance"] == cd["distance"] + 1)
    kinds = {}
    for d in decls.values():
        kinds[d.kind] = kinds.get(d.kind, 0) + 1
    lo = min((GA["gates"][cd["name"]]["to_state"]["all"], cd["name"]) for _, _, bl in chains for cd in bl)
    hi = max((GA["gates"][cd["name"]]["to_state"]["all"], cd["name"]) for _, _, bl in chains for cd in bl)
    notes = [
        ("Quoted, not opened", "grey", [
            "Each statement is the text of its declaration up to `:=`, as the file has it at the pinned commit; a "
            "line too long for the card is cut and ends ` …`. Each line links to its line of the file.",
            f"Of the {n_gates} gates, {len(decls)} are the project's ("
            + ", ".join(f"{v} declared with `{k}`" for k, v in sorted(kinds.items(), key=lambda e: -e[1]))
            + f") and {len(ABSENT)} the library's, at the foot of the chain under `periodRings`: "
            + ", ".join(f"`{n}`" for n in ABSENT) + ".",
        ]),
        ("To state it", "amber", [
            "What it takes to state a gate is `T33`'s count: what its type refers to and, from there on, "
            "everything but the proofs of theorems. It is the poster's definition, not a notion of Lean.",
            f"Over these gates it runs from {num(lo[0])} declarations (`{lo[1].split('.')[-1]}`) to {num(hi[0])} "
            f"(`{hi[1].split('.')[-1]}`).",
        ]),
        ("Text and export", "green", [
            "Whether a proof names the next gate is read from its text: a word whose last part is the last part "
            "of the next gate's name. Whether the next gate is one reference below is read from the export.",
            f"Of the {len(pairs)} steps from a gate to the next, {direct} are one reference by the export and "
            f"the text names the next gate in {named} of them. **Every gate the text names is one reference "
            "below**; the build fails otherwise. Where the export has a reference the text does not name, the "
            "card says so.",
        ]),
    ]
    h = max(c.card(0, 0, third, tt, bb, acc, draw=False, size=13.5) for tt, acc, bb in notes)
    for i, (tt, acc, bb) in enumerate(notes):
        c.card(X0 + i * (third + G), y, third, tt, bb, acc, h=h, size=13.5)
    return c
