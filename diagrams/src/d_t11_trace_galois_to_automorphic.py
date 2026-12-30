"""T11 — One proof traced: `galois_to_automorphic` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T11"
THEOREM = "galois_to_automorphic"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1781347, "library": 237273, "project": 1544074, "references": 183100437}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (9, 3), "proof": (19, 6)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (3, 3)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.galois_to_automorphic", "MainClauses.ArithmeticGeometry.Place.result",
 "MainClauses.ArithmeticGeometry.Place.Join.compatibility",
 "MainClauses.ArithmeticGeometry.isobaricReciprocity", "Collection.Top.reciprocity",
 "ReciprocityAllWeights.MainTheorems₅.reciprocity", "ReciprocityAllWeights.exactInductionAndTransfers_holds",
 "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636297), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386475),
 ("ArtinSoluble.L.middleAt", 46407), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636297), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Field.inputs", 22650),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 16, "widest_count": 129707, "tree_depth": 35, "no_gate": 316592}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (10, 23, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 55297,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81025,
 "ForMathlib": 8468,
 "Functoriality": 278786,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214369,
 "Results": 5156,
 "several": 124,
 "unplaced": 22486}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
