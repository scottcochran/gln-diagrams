"""T23 — One proof traced: `automorphyOfMotives` followed down through what lies under it.

What this module records is what `diagrams/src/lean-traces.json` says of the theorem; `tracing.build` compares
it with the file in both directions, then draws. The drawing and its checks are in `tracing.py`."""
import tracing

ID = "T23"
THEOREM = "automorphyOfMotives"
SLUG = tracing.slug(THEOREM)

# the declarations under the theorem, and the references among them
UNDER = {"all": 1799173, "library": 237591, "project": 1561582, "references": 184606844}
# the theorem's own references: (the project's, the library's)
DIRECT = {"statement": (22, 41), "proof": (24, 42)}
# the project's theorems the proof mentions; those with more than 90% of everything under them
CITED = (2, 2)
# a shortest chain of references from the theorem to its largest gate
ROUTE = ["Results.automorphyOfMotives", "Results.hasse_weil_smooth_proper",
 "MainClauses.ArithmeticGeometry.Projector.result", "Collection.Top.reciprocity",
 "ReciprocityAllWeights.MainTheorems₅.reciprocity", "ReciprocityAllWeights.exactInductionAndTransfers_holds",
 "ArtinAllFields.EF.heads"]
# the chain of gates, each with how many declarations it gates
CHAIN = [("ArtinAllFields.EF.heads", 636050), ("ArtinAllFields.EF.main_theorems_of_automorphyLifting_input", 386313),
 ("ArtinSoluble.L.middleAt", 46404), ("ArtinSoluble.L.Multivectors.exists_local", 9649),
 ("ArtinSoluble.L.BerkovichSpaces.exists_multivector", 9391),
 ("ArtinSoluble.L.BerkovichSpaces.exists_frame_interpolates", 1562),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_hasVectors", 1279),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.IsIntegral.hasVectors", 585),
 ("ArtinSoluble.L.BerkovichSpaces.IteratedIntegrals.exists_integrand_blocks", 361)]
# the largest gates whose nearest gate is the theorem
GATES = [("ArtinAllFields.EF.heads", 636050), ("RankTwoForms.geometry", 79218),
 ("FormsAsCovers.Summit.Main.pieces", 31820), ("MainClauses.ArithmeticGeometry.Field.inputs", 22500),
 ("RamanujanBound.Main.ramanujan", 21083), ("Results.hasse_weil_smooth_proper", 17369),
 ("FormsAsCovers.Summit.Main.exists_choices_le", 12881),
 ("UnramifiedPlaces.PotentialAutomorphy.automorphy", 10942)]
# the distances, the widest, the depth of the tree of gates, the declarations with no gate but the theorem
LEVELS = {"deepest": 61, "widest": 15, "widest_count": 132422, "tree_depth": 35, "no_gate": 317647}
# between these two distances lie this many % (rounded down) of the declarations
MIDDLE = (10, 22, 75)
# the project's declarations under the theorem, by the directory that declares them
DIRECTORIES = {"AbcConjecture": 35,
 "AbelianVarieties": 387,
 "AlgebraicGeometry": 66187,
 "ArtinConjecture": 385342,
 "AutomorphicForms": 81025,
 "ForMathlib": 8468,
 "Functoriality": 278831,
 "GaussianModel": 487375,
 "Motives": 1195,
 "PadicHodgeTheory": 4029,
 "Reciprocity": 214379,
 "Results": 11667,
 "several": 143,
 "unplaced": 22519}


def build():
    return tracing.build(ID, THEOREM, dict(UNDER=UNDER, DIRECT=DIRECT, CITED=CITED, ROUTE=ROUTE, CHAIN=CHAIN, GATES=GATES, LEVELS=LEVELS, MIDDLE=MIDDLE, DIRECTORIES=DIRECTORIES))
