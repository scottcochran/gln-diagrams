"""T2 — One proof traced: `ramanujan_selberg` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`.
This module also records the two facts every trace poster shares: the placement check and the first gates."""
import tracing

ID = "T2"
THEOREM = "ramanujan_selberg"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1796313, "library": 237502, "project": 1558811, "references": 184385576}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (12, 20), "proof": (30, 23)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (5, 4)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.ramanujan_selberg", "MainClauses.ArithmeticGeometry.Eigen.result",
 "MainClauses.ArithmeticGeometry.Eigen.glue", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636193), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386382),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636193), ("RankTwoForms.geometry", 79217),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Congruence.result", 25541),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 11762),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 59, "widest": 14, "widest_count": 140602, "tree_depth": 37, "no_gate": 318184}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (10, 22, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81092,
 "ForMathlib": 8468,
 "Functoriality": 278872,
 "GaussianModel": 487378,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214492,
 "Results": 9115,
 "several": 143,
 "unplaced": 22517}
# private declarations the name rules place; those placed in their own module
PLACED = (33741, 33598)
# the first gate under each theorem of Results: the gate, and the theorems it is the first gate of
FIRST_GATE = {"ArtinAllFields.EF.heads": ["arithmetic_representations_de_rham", "artin_type_implies_artin",
                             "automorphic_to_galois", "automorphyOfMotives",
                             "base_change_induction_strong_artin", "cusp_forms_are_covers",
                             "cusp_forms_equiv_irreducible_representations", "eigenvalueOneQuarter",
                             "eigenvalue_one_quarter_implies_artin", "functoriality_all_representations",
                             "galois_to_automorphic", "grandRiemann", "hasse_weil_smooth_proper",
                             "purity_and_riemann_hypothesis", "ramanujan_selberg", "riemannForMotives",
                             "riemann_hypothesis_automorphic_and_sato_tate",
                             "riemann_hypothesis_standard_and_pairs", "section_conjecture_theorem",
                             "weight_monodromy_theorem", "weights_zero_one_iff_abelian_varieties", "words"],
 "ArthurParameters.ramanujan_conjecture_arthur_form": ["arthurForm"],
 "ArthurParameters.generic_tempered_of_iwahori_fixed": ["genericTempered"],
 "PCurvatureTheory.grothendieck": ["p_curvature_theorem"],
 "MainClauses.ArithmeticGeometry.Ring.monodromy": ["periodRings"],
 "GaussianFoundations.Points.main": ["points_are_zeros_definition"],
 "Results.ramanujan_selberg": ["ramanujan"],
 "AbelianMotives.shtukas": ["shtukas_definition"]}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES, PLACED=PLACED, FIRST_GATE=FIRST_GATE))
