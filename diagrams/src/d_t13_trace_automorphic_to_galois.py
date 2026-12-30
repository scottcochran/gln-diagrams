"""T13 — One proof traced: `automorphic_to_galois` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T13"
THEOREM = "automorphic_to_galois"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1790104, "library": 237386, "project": 1552718, "references": 184121683}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (24, 56), "proof": (40, 59)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (10, 10)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.automorphic_to_galois", "Collection.Top.reciprocity",
 "ReciprocityAllWeights.MainTheorems₅.reciprocity", "ReciprocityAllWeights.exactInductionAndTransfers_holds",
 "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636157), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386382),
 ("ArtinSoluble.L.middleAt", 46374), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636157), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("RamanujanBound.Main.ramanujan", 21083),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("GeneralLinearForms.MainStatements₂.theorem_and_complements_of_transfers", 12505),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 59, "widest": 13, "widest_count": 142952, "tree_depth": 35, "no_gate": 318703}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 20, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 388,
 "AlgebraicGeometry": 55297,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 86594,
 "ForMathlib": 8469,
 "Functoriality": 278812,
 "GaussianModel": 487385,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 215048,
 "Results": 7493,
 "several": 124,
 "unplaced": 22507}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
