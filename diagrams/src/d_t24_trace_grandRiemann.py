"""T24 — One proof traced: `grandRiemann` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T24"
THEOREM = "grandRiemann"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1795809, "library": 237587, "project": 1558222, "references": 184313648}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (37, 16), "proof": (39, 17)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (2, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.grandRiemann", "Results.riemann_hypothesis_automorphic_and_sato_tate",
 "MainClauses.ArithmeticGeometry.Joint.result", "Collection.Top.transfers", "ReciprocityAllWeights.transfers",
 "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636770), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386338),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636770), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("RamanujanBound.Main.ramanujan", 21082),
 ("Results.riemann_hypothesis_standard_and_pairs", 13675),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 10992),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 14, "widest_count": 140818, "tree_depth": 35, "no_gate": 319301}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 21, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 388,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81154,
 "ForMathlib": 8469,
 "Functoriality": 276416,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214633,
 "Results": 10812,
 "several": 143,
 "unplaced": 22485}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
