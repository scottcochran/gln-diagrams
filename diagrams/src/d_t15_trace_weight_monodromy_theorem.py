"""T15 — One proof traced: `weight_monodromy_theorem` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T15"
THEOREM = "weight_monodromy_theorem"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1792859, "library": 237471, "project": 1555388, "references": 183995173}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (5, 6), "proof": (23, 41)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (4, 3)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.weight_monodromy_theorem", "MainClauses.ArithmeticGeometry.WeightMonodromyEveryPrime.result",
 "MainClauses.ArithmeticGeometry.words", "Collection.Top.langlandsGroup", "Collection.Top.transfers",
 "ReciprocityAllWeights.transfers", "ReciprocityAllWeights.exact", "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636851), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386387),
 ("ArtinSoluble.L.middleAt", 46405), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636851), ("MainClauses.ArithmeticGeometry.DescentOverNumberFields.result", 81389),
 ("RankTwoForms.geometry", 79202), ("FormsAsCovers.Summit.Main.pieces", 31820),
 ("RamanujanBound.Main.ramanujan", 21083), ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942),
 ("MainClauses.ArithmeticGeometry.Proper.modification", 10574)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 60, "widest": 15, "widest_count": 133677, "tree_depth": 35, "no_gate": 299798}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (9, 22, 76)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 65746,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81059,
 "ForMathlib": 8468,
 "Functoriality": 276412,
 "GaussianModel": 487376,
 "Motives": 1195,
 "PadicHodgeTheory": 4114,
 "Reciprocity": 215860,
 "Results": 6748,
 "several": 143,
 "unplaced": 22503}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
