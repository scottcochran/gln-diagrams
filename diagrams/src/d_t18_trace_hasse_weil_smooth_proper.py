"""T18 — One proof traced: `hasse_weil_smooth_proper` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T18"
THEOREM = "hasse_weil_smooth_proper"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1794503, "library": 237519, "project": 1556984, "references": 184073350}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (17, 41), "proof": (34, 46)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (9, 8)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.hasse_weil_smooth_proper", "MainClauses.ArithmeticGeometry.Projector.result",
 "Collection.Top.reciprocity", "ReciprocityAllWeights.MainTheorems₅.reciprocity",
 "ReciprocityAllWeights.exactInductionAndTransfers_holds", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636782), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386326),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636782), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Field.inputs", 22511),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942), ("FormsAsCovers.Summit.Main.far", 10267)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 61, "widest": 14, "widest_count": 134856, "tree_depth": 35, "no_gate": 319057}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 21, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 66187,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81025,
 "ForMathlib": 8468,
 "Functoriality": 276452,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4027,
 "Reciprocity": 214243,
 "Results": 9617,
 "several": 143,
 "unplaced": 22488}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
